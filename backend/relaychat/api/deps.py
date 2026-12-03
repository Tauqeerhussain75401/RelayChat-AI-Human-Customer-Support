import uuid
from dataclasses import dataclass
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from relaychat.core.db import get_db
from relaychat.core.security import decode_access_token
from relaychat.tenants.models import User

DbSession = Annotated[Session, Depends(get_db)]
_bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class CurrentUser:
    user: User
    tenant_id: uuid.UUID


def get_current_user(
    db: DbSession,
    creds: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
) -> CurrentUser:
    unauthorized = HTTPException(status.HTTP_401_UNAUTHORIZED, "Not authenticated")
    if creds is None:
        raise unauthorized
    try:
        claims = decode_access_token(creds.credentials)
        user_id, tenant_id = uuid.UUID(claims["sub"]), uuid.UUID(claims["tid"])
    except (jwt.PyJWTError, KeyError, ValueError):
        raise unauthorized from None

    user = db.scalar(select(User).where(User.id == user_id, User.tenant_id == tenant_id))
    if user is None or user.status != "active":
        raise unauthorized
    # Expose the tenant to PostgreSQL so Row-Level Security policies can use it (phase 7).
    db.execute(text("SELECT set_config('app.tenant_id', :tid, true)"), {"tid": str(tenant_id)})
    return CurrentUser(user=user, tenant_id=tenant_id)


Authenticated = Annotated[CurrentUser, Depends(get_current_user)]
