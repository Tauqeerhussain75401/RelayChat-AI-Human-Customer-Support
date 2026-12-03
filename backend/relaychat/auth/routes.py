import re
import secrets

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from relaychat.api.deps import Authenticated, DbSession
from relaychat.auth.schemas import LoginIn, MeOut, SignupIn, TokenOut
from relaychat.core.security import create_access_token, hash_password, verify_password
from relaychat.tenants.models import Role, Tenant, User, UserRole

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

DEFAULT_ROLES = ("owner", "admin", "manager", "agent", "viewer")


def _slugify(name: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:80] or "business"
    return f"{base}-{secrets.token_hex(3)}"


@router.post("/signup", response_model=TokenOut, status_code=status.HTTP_201_CREATED)
def signup(body: SignupIn, db: DbSession) -> TokenOut:
    """Create a tenant, its default roles and the owner user in one transaction."""
    tenant = Tenant(name=body.business_name, slug=_slugify(body.business_name))
    db.add(tenant)
    db.flush()
    roles = {name: Role(tenant_id=tenant.id, name=name) for name in DEFAULT_ROLES}
    db.add_all(roles.values())
    user = User(
        tenant_id=tenant.id, email=body.email.lower(), password_hash=hash_password(body.password)
    )
    db.add(user)
    db.flush()
    db.add(UserRole(user_id=user.id, role_id=roles["owner"].id, tenant_id=tenant.id))
    db.commit()
    return TokenOut(access_token=create_access_token(user.id, tenant.id), tenant_slug=tenant.slug)


@router.post("/login", response_model=TokenOut)
def login(body: LoginIn, db: DbSession) -> TokenOut:
    row = db.execute(
        select(User, Tenant)
        .join(Tenant, Tenant.id == User.tenant_id)
        .where(Tenant.slug == body.tenant_slug, User.email == body.email.lower())
    ).first()
    if row is None or not verify_password(body.password, row.User.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Wrong business, email or password")
    if row.User.status != "active" or row.Tenant.status != "active":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Account is not active")
    return TokenOut(
        access_token=create_access_token(row.User.id, row.Tenant.id), tenant_slug=row.Tenant.slug
    )


@router.get("/me", response_model=MeOut)
def me(current: Authenticated, db: DbSession) -> MeOut:
    tenant = db.get(Tenant, current.tenant_id)
    roles = db.scalars(
        select(Role.name)
        .join(UserRole, UserRole.role_id == Role.id)
        .where(UserRole.user_id == current.user.id, Role.tenant_id == current.tenant_id)
    ).all()
    return MeOut(
        user_id=current.user.id,
        email=current.user.email,
        tenant_id=tenant.id,
        tenant_name=tenant.name,
        tenant_slug=tenant.slug,
        roles=list(roles),
    )
