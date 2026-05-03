from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.trace import AgentTrace


class TraceRepository:

    async def create_trace(
        self,
        db: AsyncSession,
        session_id: str,
        routed_to: str,
        tool_calls: list,
        retrieved_chunk_ids: list,
        latency_ms: int,
    ) -> AgentTrace:

        trace = AgentTrace(
            session_id=session_id,
            routed_to=routed_to,
            tool_calls=tool_calls,
            retrieved_chunk_ids=retrieved_chunk_ids,
            latency_ms=latency_ms,
        )

        db.add(trace)

        await db.commit()
        await db.refresh(trace)

        return trace

    async def get_trace_by_id(
        self,
        db: AsyncSession,
        trace_id: str,
    ) -> AgentTrace | None:

        query = select(AgentTrace).where(
            AgentTrace.id == trace_id
        )

        result = await db.execute(query)

        return result.scalar_one_or_none()