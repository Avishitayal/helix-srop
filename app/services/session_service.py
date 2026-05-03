from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repositories.session_repository import (
    SessionRepository,
)


class SessionService:

    def __init__(self):

        self.session_repository = (
            SessionRepository()
        )

    async def create_session(
        self,
        db: AsyncSession,
        user_id: str,
        plan_tier: str,
    ):

        return await (
            self.session_repository
            .create_session(
                db=db,
                user_id=user_id,
                plan_tier=plan_tier,
            )
        )

    async def get_session_by_id(
        self,
        db: AsyncSession,
        session_id: str,
    ):

        return await (
            self.session_repository
            .get_session_by_id(
                db=db,
                session_id=session_id,
            )
        )