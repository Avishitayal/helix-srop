from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.db.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from app.pipeline.srop_pipeline import (
    SROPPipeline,
)


router = APIRouter(
    prefix="/v1/chat",
    tags=["Chat"],
)

pipeline = SROPPipeline()


@router.post(
    "/{session_id}",
    response_model=ChatResponse,
)
async def chat(
    session_id: str,
    request: ChatRequest,
    db: AsyncSession = Depends(get_db),
):

    try:

        result = await (
            pipeline.process_chat_message(
                db=db,
                session_id=session_id,
                user_message=request.message,
            )
        )

        return ChatResponse(
            reply=result["reply"],
            routed_to=result["routed_to"],
            trace_id=result["trace_id"],
        )

    except Exception as error:

        if str(error) == "SESSION_NOT_FOUND":

            raise HTTPException(
                status_code=404,
                detail="SESSION_NOT_FOUND",
            )

        raise HTTPException(
            status_code=500,
            detail=str(error),
        )