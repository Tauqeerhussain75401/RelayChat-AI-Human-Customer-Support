"""Import every model so Alembic and tests see the full schema."""

from relaychat.automation.models import AutomationTask
from relaychat.conversations.models import Conversation, Message
from relaychat.core.db import Base
from relaychat.devices.models import BotDevice, DeviceToken, License
from relaychat.shopify.models import Customer, Order, Shop
from relaychat.tenants.models import Role, Tenant, User, UserRole

__all__ = [
    "AutomationTask",
    "Base",
    "BotDevice",
    "Conversation",
    "Customer",
    "DeviceToken",
    "License",
    "Message",
    "Order",
    "Role",
    "Shop",
    "Tenant",
    "User",
    "UserRole",
]
