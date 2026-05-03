from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    String,
    DateTime,
    Integer,
    ForeignKey,
    JSON,
)

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base


class AgentTrace(Base):

    __tablename__ = "agent_traces"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    session_id: Mapped[str] = mapped_column(
        ForeignKey("sessions.id"),
        nullable=False,
    )

    routed_to: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    tool_calls: Mapped[list] = mapped_column(
        JSON,
        default=list,
    )

    retrieved_chunk_ids: Mapped[list] = mapped_column(
        JSON,
        default=list,
    )

    latency_ms: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )