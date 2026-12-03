def _auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_signup_creates_tenant_with_owner_role(client, signup):
    out = signup()
    r = client.get("/api/v1/auth/me", headers=_auth(out["access_token"]))
    assert r.status_code == 200
    body = r.json()
    assert body["email"] == "owner@example.com"
    assert body["tenant_name"] == "Karachi Shoes"
    assert body["tenant_slug"] == out["tenant_slug"]
    assert body["roles"] == ["owner"]


def test_login_with_right_and_wrong_password(client, signup):
    out = signup(business="Lahore Bags", email="a@lahore.pk")
    ok = client.post(
        "/api/v1/auth/login",
        json={
            "tenant_slug": out["tenant_slug"],
            "email": "A@lahore.pk",
            "password": "a-strong-pass",
        },
    )
    assert ok.status_code == 200
    bad = client.post(
        "/api/v1/auth/login",
        json={
            "tenant_slug": out["tenant_slug"],
            "email": "a@lahore.pk",
            "password": "wrong-pass-1",
        },
    )
    assert bad.status_code == 401


def test_same_email_in_two_tenants_stays_separate(client, signup):
    a = signup(business="Store A", email="same@example.com")
    b = signup(business="Store B", email="same@example.com")
    me_a = client.get("/api/v1/auth/me", headers=_auth(a["access_token"])).json()
    me_b = client.get("/api/v1/auth/me", headers=_auth(b["access_token"])).json()
    assert me_a["tenant_id"] != me_b["tenant_id"]
    assert me_a["user_id"] != me_b["user_id"]


def test_me_rejects_missing_and_forged_tokens(client):
    assert client.get("/api/v1/auth/me").status_code == 401
    assert client.get("/api/v1/auth/me", headers=_auth("not-a-jwt")).status_code == 401


def test_short_password_rejected(client):
    r = client.post(
        "/api/v1/auth/signup",
        json={"business_name": "X Store", "email": "x@example.com", "password": "short"},
    )
    assert r.status_code == 422
