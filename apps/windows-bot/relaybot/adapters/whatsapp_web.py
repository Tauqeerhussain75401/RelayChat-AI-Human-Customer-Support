"""WhatsApp Web adapter (built in phase 2).

Plan: Playwright with a persistent browser profile under %LOCALAPPDATA%/RelayChat, so the
merchant scans the QR code once. The profile stays on the PC and is never uploaded.
Every send goes through relaybot.pacing.Pacer.
"""

from relaybot.adapters.base import InboundMessage, OutboundMessage, SendResult
from relaybot.pacing import Pacer


class WhatsAppWebAdapter:
    name = "whatsapp_web"

    def __init__(self, pacer: Pacer | None = None):
        self.pacer = pacer or Pacer()

    def is_connected(self) -> bool:
        return False

    def fetch_unread(self, limit: int = 20) -> list[InboundMessage]:
        raise NotImplementedError("Phase 2")

    def mark_read(self, phone: str) -> None:
        raise NotImplementedError("Phase 2")

    def send(self, message: OutboundMessage) -> SendResult:
        raise NotImplementedError("Phase 2")
