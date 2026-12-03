import uuid

from sqlalchemy import ForeignKeyConstraint, Index, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from relaychat.core.db import Base, TenantMixin


class Conversation(TenantMixin, Base):
    __tablename__ = "conversations"
    __table_args__ = (
        UniqueConstraint("id", "tenant_id"),
        ForeignKeyConstraint(["customer_id", "tenant_id"], ["customers.id", "customers.tenant_id"]),
        ForeignKeyConstraint(["assigned_user_id", "tenant_id"], ["users.id", "users.tenant_id"]),
    )

    customer_id: Mapped[uuid.UUID]
    assigned_user_id: Mapped[uuid.UUID | None]
    # ai_handling -> human_required -> human_handling -> closed (doc section 8)
    status: Mapped[str] = mapped_column(
        String(30), default="ai_handling", server_default="ai_handling"
    )
    priority: Mapped[str] = mapped_column(String(20), default="normal", server_default="normal")
    ai_paused: Mapped[bool] = mapped_column(default=False, server_default="false")


class Message(TenantMixin, Base):
    __tablename__ = "messages"
    __table_args__ = (
        # Composite key so a message can never point at another tenant's conversation.
        ForeignKeyConstraint(
            ["conversation_id", "tenant_id"], ["conversations.id", "conversations.tenant_id"]
        ),
        # The same WhatsApp message must not be stored twice (bot retries, duplicate reads).
        UniqueConstraint("tenant_id", "provider_message_id"),
        Index("ix_messages_conversation_created", "conversation_id", "created_at"),
    )

    conversation_id: Mapped[uuid.UUID]
    direction: Mapped[str] = mapped_column(String(20))  # inbound | outbound
    sender_type: Mapped[str] = mapped_column(String(20))  # customer | ai | agent | system
    content: Mapped[str | None] = mapped_column(Text)
    provider_message_id: Mapped[str | None] = mapped_column(String(255))
