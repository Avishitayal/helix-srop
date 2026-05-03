from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repositories.message_repository import (
    MessageRepository,
)


class MessageService:

    def __init__(self):

        self.message_repository = (
            MessageRepository()
        )

    async def create_message(
        self,
        db: AsyncSession,
        session_id: str,
        role: str,
        content: str,
    ):

        return await self.message_repository.create_message(
            db=db,
            session_id=session_id,
            role=role,
            content=content,
        )

    async def get_session_messages(
        self,
        db: AsyncSession,
        session_id: str,
    ):

        return await self.message_repository.get_session_messages(
            db=db,
            session_id=session_id,
        )