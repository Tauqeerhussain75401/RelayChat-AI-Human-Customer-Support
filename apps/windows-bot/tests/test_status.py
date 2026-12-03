from relaybot.status import BotStatus


def test_status_rows_cover_main_screen_fields():
    names = [n for n, _ in BotStatus().rows()]
    assert names == [
        "Bot",
        "License",
        "WhatsApp",
        "Backend",
        "AI",
        "Pending tasks",
        "Messages processed",
        "Last sync",
    ]
