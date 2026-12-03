import uuid

from sqlalchemy import ForeignKey, ForeignKeyConstraint, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from relaychat.core.db import Base, IdMixin, TenantMixin


class Tenant(IdMixin, Base):
    """One business account in the SaaS. All other data hangs off a tenant."""

    __tablename__ = "tenants"

    name: Mapped[str] = mapped_column(String(200))
    slug: Mapped[str] = mapped_column(String(100), unique=True)
    status: Mapped[str] = mapped_column(String(30), default="active", server_default="active")


class User(TenantMixin, Base):
    __tablename__ = "users"
    __table_args__ = (
        UniqueConstraint("tenant_id", "email"),
        UniqueConstraint("id", "tenant_id"),
    )

    email: Mapped[str] = mapped_column(String(255))
    password_hash: Mapped[str]
    status: Mapped[str] = mapped_column(String(30), default="active", server_default="active")


class Role(TenantMixin, Base):
    """Owner, Admin, Manager, Agent, Viewer (architecture doc, section 8)."""

    __tablename__ = "roles"
    __table_args__ = (UniqueConstraint("tenant_id", "name"), UniqueConstraint("id", "tenant_id"))

    name: Mapped[str] = mapped_column(String(50))


class UserRole(Base):
    __tablename__ = "user_roles"
    __table_args__ = (
        ForeignKeyConstraint(["user_id", "tenant_id"], ["users.id", "users.tenant_id"]),
        ForeignKeyConstraint(["role_id", "tenant_id"], ["roles.id", "roles.tenant_id"]),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    role_id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    tenant_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("tenants.id"))
