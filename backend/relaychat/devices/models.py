import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKeyConstraint, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from relaychat.core.db import Base, TenantMixin


class License(TenantMixin, Base):
    """Device entitlement. Not a replacement for the Shopify subscription (doc section 3A)."""

    __tablename__ = "licenses"
    __table_args__ = (UniqueConstraint("id", "tenant_id"),)

    license_hash: Mapped[str] = mapped_column(unique=True)
    status: Mapped[str] = mapped_column(String(30), default="pending", server_default="pending")
    max_devices: Mapped[int] = mapped_column(default=1, server_default="1")
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class BotDevice(TenantMixin, Base):
    """A Windows Bot install on a merchant's PC. It runs the WhatsApp Web session."""

    __tablename__ = "bot_devices"
    __table_args__ = (
        UniqueConstraint("id", "tenant_id"),
        ForeignKeyConstraint(["license_id", "tenant_id"], ["licenses.id", "licenses.tenant_id"]),
    )

    license_id: Mapped[uuid.UUID]
    device_name: Mapped[str | None] = mapped_column(String(200))
    status: Mapped[str] = mapped_column(String(30), default="inactive", server_default="inactive")
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class DeviceToken(TenantMixin, Base):
    __tablename__ = "device_tokens"
    __table_args__ = (
        ForeignKeyConstraint(
            ["device_id", "tenant_id"], ["bot_devices.id", "bot_devices.tenant_id"]
        ),
    )

    device_id: Mapped[uuid.UUID]
    token_hash: Mapped[str] = mapped_column(unique=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
