from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.session import Session


class SessionRepository:

    async def create_session(
        self,
        db: AsyncSession,
        user_id: str,
        plan_tier: str,
    ) -> Session:

        session = Session(
            user_id=user_id,
            plan_tier=plan_tier,
            state={
                "turn_count": 0,
                "last_agent": None,
            },
        )

        db.add(session)

        await db.commit()
        await db.refresh(session)

        return session

    async def get_session_by_id(
        self,
        db: AsyncSession,
        session_id: str,
    ) -> Session | None:

        query = select(Session).where(
            Session.id == session_id
        )

        result = await db.execute(query)

        return result.scalar_one_or_none()