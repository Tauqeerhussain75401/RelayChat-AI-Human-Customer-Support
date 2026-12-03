from dataclasses import dataclass


@dataclass
class BotStatus:
    """What the main screen shows (architecture doc, section 3C)."""

    bot_on: bool = False
    license: str = "Not activated"
    whatsapp: str = "Not connected"
    backend: str = "Not connected"
    ai: str = "Unknown"
    pending_tasks: int = 0
    messages_processed: int = 0
    last_sync: str = "Never"

    def rows(self) -> list[tuple[str, str]]:
        return [
            ("Bot", "ON" if self.bot_on else "OFF"),
            ("License", self.license),
            ("WhatsApp", self.whatsapp),
            ("Backend", self.backend),
            ("AI", self.ai),
            ("Pending tasks", str(self.pending_tasks)),
            ("Messages processed", str(self.messages_processed)),
            ("Last sync", self.last_sync),
        ]
