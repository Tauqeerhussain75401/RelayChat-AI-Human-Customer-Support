"""Ban-risk guards for the WhatsApp Web adapter.

WhatsApp flags accounts that reply instantly, message strangers in bulk or send around the
clock. These rules make the bot behave like one careful human agent.
"""

import random
from dataclasses import dataclass, field
from datetime import date


@dataclass
class PacingPolicy:
    daily_send_cap: int = 300
    cold_message_daily_cap: int = 20  # messages to people who have not written first
    min_read_delay_s: float = 4.0
    max_read_delay_s: float = 20.0
    typing_chars_per_s: float = 6.0
    max_typing_s: float = 25.0


@dataclass
class PacingState:
    day: date = field(default_factory=date.today)
    sent_today: int = 0
    cold_sent_today: int = 0


class Pacer:
    def __init__(self, policy: PacingPolicy | None = None, rng: random.Random | None = None):
        self.policy = policy or PacingPolicy()
        self.state = PacingState()
        self._rng = rng or random.Random()

    def _roll_day(self, today: date) -> None:
        if today != self.state.day:
            self.state = PacingState(day=today)

    def may_send(self, *, customer_wrote_first: bool, today: date | None = None) -> bool:
        self._roll_day(today or date.today())
        if self.state.sent_today >= self.policy.daily_send_cap:
            return False
        if (
            not customer_wrote_first
            and self.state.cold_sent_today >= self.policy.cold_message_daily_cap
        ):
            return False
        return True

    def record_send(self, *, customer_wrote_first: bool, today: date | None = None) -> None:
        self._roll_day(today or date.today())
        self.state.sent_today += 1
        if not customer_wrote_first:
            self.state.cold_sent_today += 1

    def read_delay(self) -> float:
        """Seconds to wait before opening an unread chat."""
        return self._rng.uniform(self.policy.min_read_delay_s, self.policy.max_read_delay_s)

    def typing_delay(self, text: str) -> float:
        """Seconds to show 'typing...' for a reply of this length, with jitter."""
        base = len(text) / self.policy.typing_chars_per_s
        return min(self.policy.max_typing_s, base * self._rng.uniform(0.8, 1.3) + 1.0)
