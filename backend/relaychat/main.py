from fastapi import FastAPI

from relaychat.api import health
from relaychat.auth import routes as auth_routes


def create_app() -> FastAPI:
    app = FastAPI(title="RelayChat API", version="0.1.0")
    app.include_router(health.router)
    app.include_router(auth_routes.router)
    return app


app = create_app()
