import os

# Point the app at the test database before anything imports the settings.
os.environ.setdefault(
    "RELAYCHAT_DATABASE_URL",
    "postgresql+psycopg://relaychat:relaychat@localhost:5432/relaychat_test",
)
os.environ.setdefault("RELAYCHAT_JWT_SECRET", "test-secret-that-is-long-enough-for-hs256")

from pathlib import Path  # noqa: E402

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402

from relaychat.core.db import engine  # noqa: E402
from relaychat.main import app  # noqa: E402

BACKEND = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session", autouse=True)
def migrated_db():
    """Run the real Alembic migrations, so tests also prove the migration works."""
    cfg = Config(str(BACKEND / "alembic.ini"))
    cfg.set_main_option("script_location", str(BACKEND / "migrations"))
    cfg.attributes["database_url"] = os.environ["RELAYCHAT_DATABASE_URL"]
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public"))
    command.upgrade(cfg, "head")
    yield
    command.downgrade(cfg, "base")


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture
def signup(client):
    def _signup(business="Karachi Shoes", email="owner@example.com", password="a-strong-pass"):
        r = client.post(
            "/api/v1/auth/signup",
            json={"business_name": business, "email": email, "password": password},
        )
        assert r.status_code == 201, r.text
        return r.json()

    return _signup
