from datetime import datetime

from sqlalchemy import DateTime, Index, String, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from relaychat.core.db import Base, TenantMixin

TASK_STATES = (
    "pending",
    "assigned",
    "processing",
    "completed",
    "failed",
    "retry",
    "cancelled",
    "expired",
)


class AutomationTask(TenantMixin, Base):
    """The database row is the source of truth for a task. Celery only carries the task id."""

    __tablename__ = "automation_tasks"
    __table_args__ = (
        UniqueConstraint("tenant_id", "idempotency_key"),
        Index("ix_automation_tasks_status_available", "status", "available_at"),
    )

    task_type: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(30), default="pending", server_default="pending")
    payload: Mapped[dict] = mapped_column(JSONB, default=dict, server_default="{}")
    idempotency_key: Mapped[str] = mapped_column(String(200))
    attempts: Mapped[int] = mapped_column(default=0, server_default="0")
    available_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
