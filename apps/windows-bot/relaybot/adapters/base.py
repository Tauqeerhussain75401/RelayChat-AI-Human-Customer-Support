# Keep in sync with backend/relaychat/whatsapp/adapter.py (phase 2 moves it to a shared package).
"""The messaging contract shared by every WhatsApp adapter.

MVP: the Windows Bot implements this with WhatsApp Web automation on the merchant's PC.
Phase 6: a Cloud API adapter implements the same contract as a backup.
The backend and AI orchestrator only ever talk to this interface.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Protocol


@dataclass(frozen=True)
class InboundMessage:
    provider_message_id: str
    phone: str
    text: str | None
    received_at: datetime
    media_paths: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class OutboundMessage:
    idempotency_key: str  # the backend never sends the same key twice
    phone: str
    text: str
    media_paths: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class SendResult:
    idempotency_key: str
    ok: bool
    provider_message_id: str | None = None
    error: str | None = None


class WhatsAppAdapter(Protocol):
    name: str

    def is_connected(self) -> bool: ...

    def fetch_unread(self, limit: int = 20) -> list[InboundMessage]: ...

    def mark_read(self, phone: str) -> None: ...

    def send(self, message: OutboundMessage) -> SendResult: ...
