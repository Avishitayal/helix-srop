from datetime import datetime
from uuid import uuid4

from sqlalchemy import String, DateTime, JSON
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import Mapped

from app.core.database import Base


class Session(Base):

    __tablename__ = "sessions"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    user_id: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    plan_tier: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    state: Mapped[dict] = mapped_column(
        JSON,
        default=dict,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )