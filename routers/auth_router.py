from fastapi import APIRouter, Depends, HTTPException, status, Form, Request
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from slowapi import Limiter
from slowapi.util import get_remote_address

from database import users_db
from auth import verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES

limiter = Limiter(key_func=get_remote_address)
router = APIRouter(tags=["Autenticação"])


@router.post("/token")
@limiter.limit("5/minute")
async def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    mfa_code: str = Form(None),
):
    user = users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Credenciais incorretas")

    if user.get("mfa_enabled"):
        if mfa_code != "123456":
            raise HTTPException(
                status_code=403, detail="Código MFA obrigatório ou inválido"
            )

    if user["role"] == "m2m":
        scopes = ["events:read_only", "events:m2m_integration"]
    elif user["role"] == "organizador":
        scopes = ["events:read", "events:write"]
    else:
        scopes = ["events:admin"]

    access_token = create_access_token(
        data={"sub": user["username"], "role": user["role"], "scopes": scopes},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    return {"access_token": access_token, "token_type": "bearer"}
