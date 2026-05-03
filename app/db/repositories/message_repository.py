from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.message import Message


class MessageRepository:

    async def create_message(
        self,
        db: AsyncSession,
        session_id: str,
        role: str,
        content: str,
    ) -> Message:

        message = Message(
            session_id=session_id,
            role=role,
            content=content,
        )

        db.add(message)

        await db.commit()
        await db.refresh(message)

        return message

    async def get_session_messages(
        self,
        db: AsyncSession,
        session_id: str,
    ) -> list[Message]:

        query = (
            select(Message)
            .where(Message.session_id == session_id)
            .order_by(Message.created_at.asc())
        )

        result = await db.execute(query)

        return list(result.scalars().all())