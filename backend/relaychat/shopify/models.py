import uuid

from sqlalchemy import ForeignKeyConstraint, Index, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from relaychat.core.db import Base, TenantMixin


class Shop(TenantMixin, Base):
    __tablename__ = "shops"
    __table_args__ = (
        UniqueConstraint("id", "tenant_id"),
        UniqueConstraint("tenant_id", "shopify_shop_id"),
    )

    shop_domain: Mapped[str] = mapped_column(String(255), unique=True)
    shopify_shop_id: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(30), default="active", server_default="active")


class Customer(TenantMixin, Base):
    __tablename__ = "customers"
    __table_args__ = (
        UniqueConstraint("id", "tenant_id"),
        UniqueConstraint("tenant_id", "phone"),
        ForeignKeyConstraint(["shop_id", "tenant_id"], ["shops.id", "shops.tenant_id"]),
    )

    shop_id: Mapped[uuid.UUID]
    shopify_customer_id: Mapped[str | None] = mapped_column(String(100))
    name: Mapped[str | None] = mapped_column(String(200))
    phone: Mapped[str] = mapped_column(String(30))


class Order(TenantMixin, Base):
    __tablename__ = "orders"
    __table_args__ = (
        UniqueConstraint("id", "tenant_id"),
        UniqueConstraint("tenant_id", "shopify_order_id"),
        ForeignKeyConstraint(["shop_id", "tenant_id"], ["shops.id", "shops.tenant_id"]),
        ForeignKeyConstraint(["customer_id", "tenant_id"], ["customers.id", "customers.tenant_id"]),
        Index("ix_orders_tenant_address_status", "tenant_id", "address_status"),
    )

    shop_id: Mapped[uuid.UUID]
    customer_id: Mapped[uuid.UUID | None]
    shopify_order_id: Mapped[str] = mapped_column(String(100))
    order_number: Mapped[str | None] = mapped_column(String(100))
    address_status: Mapped[str] = mapped_column(
        String(30), default="pending", server_default="pending"
    )
    sync_status: Mapped[str] = mapped_column(
        String(30), default="pending", server_default="pending"
    )
