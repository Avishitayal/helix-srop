from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.db.schemas.trace import TraceResponse

from app.services.trace_service import TraceService


router = APIRouter(
    prefix="/v1/traces",
    tags=["Traces"],
)

trace_service = TraceService()


@router.get(
    "/{trace_id}",
    response_model=TraceResponse,
)
async def get_trace(
    trace_id: str,
    db: AsyncSession = Depends(get_db),
):

    trace = await trace_service.get_trace(
        db=db,
        trace_id=trace_id,
    )

    if not trace:
        raise HTTPException(
            status_code=404,
            detail="TRACE_NOT_FOUND",
        )

    return TraceResponse(
        trace_id=trace.id,
        session_id=trace.session_id,
        routed_to=trace.routed_to,
        tool_calls=trace.tool_calls,
        retrieved_chunk_ids=trace.retrieved_chunk_ids,
        latency_ms=trace.latency_ms,
    )