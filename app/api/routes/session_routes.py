from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.db.schemas.session import (
    CreateSessionRequest,
    CreateSessionResponse,
)

from app.services.session_service import (
    SessionService,
)


router = APIRouter(
    prefix="/v1/sessions",
    tags=["Sessions"],
)

session_service = SessionService()


@router.post(
    "",
    response_model=CreateSessionResponse,
)
async def create_session(
    request: CreateSessionRequest,
    db: AsyncSession = Depends(get_db),
):

    session = await session_service.create_session(
        db=db,
        user_id=request.user_id,
        plan_tier=request.plan_tier,
    )

    return CreateSessionResponse(
        session_id=session.id,
    )