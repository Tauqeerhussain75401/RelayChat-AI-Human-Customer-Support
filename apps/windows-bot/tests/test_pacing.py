import random
from datetime import date

from relaybot.pacing import Pacer, PacingPolicy

D1, D2 = date(2026, 12, 3), date(2026, 12, 4)


def test_daily_cap_blocks_then_resets_next_day():
    p = Pacer(PacingPolicy(daily_send_cap=2))
    for _ in range(2):
        assert p.may_send(customer_wrote_first=True, today=D1)
        p.record_send(customer_wrote_first=True, today=D1)
    assert not p.may_send(customer_wrote_first=True, today=D1)
    assert p.may_send(customer_wrote_first=True, today=D2)


def test_cold_messages_have_their_own_lower_cap():
    p = Pacer(PacingPolicy(daily_send_cap=100, cold_message_daily_cap=1))
    p.record_send(customer_wrote_first=False, today=D1)
    assert not p.may_send(customer_wrote_first=False, today=D1)
    assert p.may_send(customer_wrote_first=True, today=D1)


def test_delays_stay_within_policy():
    p = Pacer(rng=random.Random(7))
    for _ in range(50):
        assert 4.0 <= p.read_delay() <= 20.0
        assert 1.0 <= p.typing_delay("Assalam o alaikum! Apna ghar ka number bata dein.") <= 25.0
    assert p.typing_delay("x" * 10_000) == 25.0
