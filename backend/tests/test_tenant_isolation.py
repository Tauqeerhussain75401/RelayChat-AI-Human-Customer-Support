"""The database itself must refuse links between two tenants' records."""

import uuid

import pytest
from sqlalchemy.exc import IntegrityError

from relaychat.core.db import SessionLocal
from relaychat.models import Conversation, Customer, Message, Order, Shop, Tenant


def _tenant_with_customer(db, label):
    t = Tenant(name=label, slug=f"{label}-{uuid.uuid4().hex[:6]}")
    db.add(t)
    db.flush()
    s = Shop(tenant_id=t.id, shop_domain=f"{t.slug}.myshopify.com", shopify_shop_id=t.slug)
    db.add(s)
    db.flush()
    c = Customer(tenant_id=t.id, shop_id=s.id, phone=f"+92300{uuid.uuid4().int % 10**7:07d}")
    db.add(c)
    db.flush()
    return t, s, c


def test_order_cannot_point_at_another_tenants_customer():
    with SessionLocal() as db:
        ta, sa, _ = _tenant_with_customer(db, "a")
        _, _, cb = _tenant_with_customer(db, "b")
        db.add(Order(tenant_id=ta.id, shop_id=sa.id, customer_id=cb.id, shopify_order_id="1001"))
        with pytest.raises(IntegrityError):
            db.flush()
        db.rollback()


def test_message_cannot_point_at_another_tenants_conversation():
    with SessionLocal() as db:
        ta, _, _ = _tenant_with_customer(db, "a")
        tb, _, cb = _tenant_with_customer(db, "b")
        conv_b = Conversation(tenant_id=tb.id, customer_id=cb.id)
        db.add(conv_b)
        db.flush()
        db.add(
            Message(
                tenant_id=ta.id,
                conversation_id=conv_b.id,
                direction="inbound",
                sender_type="customer",
                content="salam",
            )
        )
        with pytest.raises(IntegrityError):
            db.flush()
        db.rollback()


def test_duplicate_whatsapp_message_is_refused():
    with SessionLocal() as db:
        t, _, c = _tenant_with_customer(db, "dup")
        conv = Conversation(tenant_id=t.id, customer_id=c.id)
        db.add(conv)
        db.flush()
        for _ in range(2):
            db.add(
                Message(
                    tenant_id=t.id,
                    conversation_id=conv.id,
                    direction="inbound",
                    sender_type="customer",
                    content="hi",
                    provider_message_id="wa-123",
                )
            )
        with pytest.raises(IntegrityError):
            db.flush()
        db.rollback()
