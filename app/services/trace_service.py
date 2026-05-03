from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repositories.trace_repository import (
    TraceRepository,
)


class TraceService:

    def __init__(self):

        self.trace_repository = TraceRepository()

    async def create_trace(
        self,
        db: AsyncSession,
        session_id: str,
        routed_to: str,
        tool_calls: list,
        retrieved_chunk_ids: list,
        latency_ms: int,
    ):

        return await self.trace_repository.create_trace(
            db=db,
            session_id=session_id,
            routed_to=routed_to,
            tool_calls=tool_calls,
            retrieved_chunk_ids=retrieved_chunk_ids,
            latency_ms=latency_ms,
        )

    async def get_trace(
        self,
        db: AsyncSession,
        trace_id: str,
    ):

        return await self.trace_repository.get_trace_by_id(
            db=db,
            trace_id=trace_id,
        )