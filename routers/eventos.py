import jwt
from auth import SECRET_KEY, ALGORITHM
from database import eventos_db, users_db
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.security import OAuth2PasswordBearer
from models import EventoDB, EventoPublic, EventoCreate
from fastapi import Query, APIRouter, Request, Depends, HTTPException, status

router = APIRouter(prefix="/eventos", tags=["Eventos"])
templates = Jinja2Templates(directory="templates")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None or username not in users_db:
            raise HTTPException(status_code=401, detail="Usuário não encontrado")
        return users_db[username]
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token inválido")


def verify_ownership(evento_id: int, current_user: dict = Depends(get_current_user)):
    evento = next((e for e in eventos_db if e.get("id") == evento_id), None)
    if not evento:
        raise HTTPException(status_code=404, detail="Evento não encontrado")

    if (
        current_user["role"] == "organizador"
        and evento.get("organizador") != current_user["username"]
    ):
        raise HTTPException(
            status_code=403,
            detail="Acesso negado: Você não é o organizador deste evento.",
        )
    return evento


@router.get("/view", response_class=HTMLResponse)
def listar_eventos_html(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="lista_eventos.html",
        context={"eventos": eventos_db},
    )


@router.get("/view/{evento_id}", response_class=HTMLResponse)
def ver_evento_html(request: Request, evento_id: int):
    evento_encontrado = next((e for e in eventos_db if e.get("id") == evento_id), None)
    return templates.TemplateResponse(
        request=request,
        name="detalhe_evento.html",
        context={"evento": evento_encontrado},
    )


@router.get("/")
def listar_eventos():
    return {"eventos": eventos_db}


@router.put("/{evento_id}")
def editar_evento(
    evento_id: int,
    evento_atualizado: EventoCreate,
    evento_banco: dict = Depends(verify_ownership),
):
    evento_banco["nome"] = evento_atualizado.nome
    evento_banco["organizador"] = evento_atualizado.organizador
    return {"mensagem": "Evento atualizado com sucesso", "evento": evento_banco}


@router.get("/busca")
def buscar_eventos(nome: str = Query(..., pattern=r"^[a-zA-Z0-9À-ÿ\s]+$")):
    resultados = [e for e in eventos_db if nome.lower() in e.get("nome", "").lower()]
    return {"eventos": resultados}
