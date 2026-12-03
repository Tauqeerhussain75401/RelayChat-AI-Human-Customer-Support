# Windows Bot

PySide6 desktop app that runs on the merchant's PC and hosts the WhatsApp Web session.

```powershell
cd apps\windows-bot
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
python -m relaybot.main     # opens the status window
pytest -q
```

- `relaybot/adapters/base.py` is the messaging contract shared with the backend.
- `relaybot/adapters/whatsapp_web.py` is the WhatsApp Web adapter (phase 2).
- `relaybot/pacing.py` holds the ban-risk guards: daily caps, a lower cap for cold messages,
  and human-like read and typing delays.

The WhatsApp session stays on the PC in the user's profile folder and is never uploaded.
