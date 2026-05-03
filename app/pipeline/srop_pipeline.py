import asyncio
import re
import time
from typing import Any

from google.genai import types

from sqlalchemy.ext.asyncio import (
    AsyncSession,
)

from app.agents.runner import (
    runner,
    session_service,
)

from app.services.message_service import (
    MessageService,
)

from app.services.session_service import (
    SessionService,
)

from app.services.trace_service import (
    TraceService,
)

from app.core.logger import logger

from app.core.exceptions import (
    SessionNotFoundError,
    UpstreamTimeoutError,
)

from app.core.config import settings


class SROPPipeline:

    def __init__(self):

        self.message_service = (
            MessageService()
        )

        self.session_service = (
            SessionService()
        )

        self.trace_service = (
            TraceService()
        )

    async def process_chat_message(
        self,
        db: AsyncSession,
        session_id: str,
        user_message: str,
    ) -> dict[str, Any]:

        start_time = time.perf_counter()

        logger.info(
            f"Processing session: "
            f"{session_id}"
        )

        # STEP 1 → Load Session

        session = await (
            self.session_service
            .get_session_by_id(
                db=db,
                session_id=session_id,
            )
        )

        if not session:

            raise SessionNotFoundError(
                "Session not found"
            )

        # STEP 2 → Save User Message

        await self.message_service.create_message(
            db=db,
            session_id=session_id,
            role="user",
            content=user_message,
        )

        # STEP 3 → Load Conversation History

        messages = await (
            self.message_service
            .get_session_messages(
                db=db,
                session_id=session_id,
            )
        )

        # STEP 4 → Build Prompt Context

        full_prompt = (
            self._build_context(
                messages
            )
        )

        # STEP 5 → Ensure ADK Runtime Session

        existing_session = None

        try:

            existing_session = (
                await session_service
                .get_session(
                    app_name="helix_srop",
                    user_id=session.user_id,
                    session_id=session_id,
                )
            )

        except Exception:

            existing_session = None

        if existing_session is None:

            await session_service.create_session(
                app_name="helix_srop",
                user_id=session.user_id,
                session_id=session_id,
            )

        assistant_reply = ""

        routed_to = "unknown"

        tool_calls = []

        retrieved_chunk_ids = []

        try:

            # STEP 6 → Collect ADK Events

            async def collect_events():

                events = []

                async for event in runner.run_async(
                    user_id=session.user_id,

                    session_id=session_id,

                    new_message=types.Content(
                        role="user",
                        parts=[
                            types.Part(
                                text=full_prompt
                            )
                        ],
                    ),
                ):

                    events.append(event)

                return events

            events = await asyncio.wait_for(
                collect_events(),
                timeout=(
                    settings
                    .LLM_TIMEOUT_SECONDS
                ),
            )

            # STEP 7 → Process Events

            for event in events:

                logger.info("=" * 80)

                logger.info(
                    f"EVENT TYPE: "
                    f"{type(event)}"
                )

                logger.info(str(event))

                logger.info("=" * 80)

                # Extract assistant text

                event_text = (
                    self._extract_text(
                        event
                    )
                )

                if event_text:

                    assistant_reply += (
                        event_text
                    )

                # Stable routing extraction

                event_string = str(
                    event
                ).lower()

                if (
                    "knowledge_agent"
                    in event_string
                ):

                    routed_to = (
                        "knowledge_agent"
                    )

                elif (
                    "account_agent"
                    in event_string
                ):

                    routed_to = (
                        "account_agent"
                    )

                # Extract actions

                actions = getattr(
                    event,
                    "actions",
                    None,
                )

                if actions:

                    tool_calls.append(
                        {
                            "actions": (
                                str(actions)
                            )
                        }
                    )

                # Extract chunk IDs

                if (
                    "chunk_id"
                    in event_string
                ):

                    chunk_matches = re.findall(
                        (
                            r"chunk_id['\"]?: "
                            r"['\"]([^'\"]+)"
                        ),
                        event_string,
                    )

                    for chunk_id in (
                        chunk_matches
                    ):

                        if (
                            chunk_id
                            not in
                            retrieved_chunk_ids
                        ):

                            retrieved_chunk_ids.append(
                                chunk_id
                            )

                # Extract tool usage

                if (
                    "search_docs_tool"
                    in event_string
                ):

                    tool_calls.append(
                        {
                            "tool_name": (
                                "search_docs_tool"
                            )
                        }
                    )

        except asyncio.TimeoutError as error:

            logger.error(
                f"LLM timeout: "
                f"{str(error)}"
            )

            raise UpstreamTimeoutError(
                "LLM request timed out"
            )

        # STEP 8 → Compute Latency

        latency_ms = int(
            (
                time.perf_counter()
                - start_time
            ) * 1000
        )

        # STEP 9 → Save Assistant Message

        await self.message_service.create_message(
            db=db,
            session_id=session_id,
            role="assistant",
            content=assistant_reply,
        )

        # STEP 10 → Update Session State

        await self._update_session_state(
            db=db,
            session=session,
            routed_to=routed_to,
        )

        # STEP 11 → Save Trace

        trace = await (
            self.trace_service
            .create_trace(
                db=db,
                session_id=session_id,
                routed_to=routed_to,
                tool_calls=tool_calls,
                retrieved_chunk_ids=(
                    retrieved_chunk_ids
                ),
                latency_ms=latency_ms,
            )
        )

        logger.info(
            f"Completed trace: "
            f"{trace.id}"
        )

        # STEP 12 → Return Response

        return {
            "reply": assistant_reply,
            "routed_to": routed_to,
            "trace_id": trace.id,
        }

    def _build_context(
        self,
        messages,
    ) -> str:

        context = []

        for message in messages:

            context.append(
                (
                    f"{message.role}: "
                    f"{message.content}"
                )
            )

        return "\n".join(
            context
        )

    def _extract_text(
        self,
        event,
    ) -> str:

        try:

            if (
                hasattr(event, "content")
                and event.content
            ):

                if (
                    hasattr(
                        event.content,
                        "parts",
                    )
                    and event.content.parts
                ):

                    text_parts = []

                    for part in (
                        event.content.parts
                    ):

                        if (
                            hasattr(
                                part,
                                "text",
                            )
                            and part.text
                        ):

                            text_parts.append(
                                part.text
                            )

                    return "".join(
                        text_parts
                    )

        except Exception as error:

            logger.error(
                str(error)
            )

        return ""

    async def _update_session_state(
        self,
        db: AsyncSession,
        session,
        routed_to: str,
    ) -> None:

        session.state["turn_count"] = (
            session.state.get(
                "turn_count",
                0,
            ) + 1
        )

        session.state["last_agent"] = (
            routed_to
        )

        await db.commit()