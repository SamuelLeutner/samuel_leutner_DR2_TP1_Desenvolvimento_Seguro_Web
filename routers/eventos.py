import uuid
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from models import EventoDB, EventoPublic, EventoCreate
from database import eventos_db

router = APIRouter(prefix="/eventos", tags=["Eventos"])

templates = Jinja2Templates(directory="templates")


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


@router.post("/")
def criar_evento(evento: dict):
    eventos_db.append(evento)
    return {"mensagem": "Evento criado com sucesso", "evento": evento}


@router.post("/seguro", response_model=EventoPublic)
def criar_evento_seguro(evento: EventoCreate):
    novo_evento = EventoDB(
        id=1,
        nome=evento.nome,
        organizador_id=evento.organizador_id,
        audit_token=str(uuid.uuid4()),
    )
    return novo_evento


@router.post("/inseguro")
def criar_evento_inseguro(evento: EventoCreate):
    novo_evento = EventoDB(
        id=2,
        nome=evento.nome,
        organizador_id=evento.organizador_id,
        audit_token=str(uuid.uuid4()),
    )
    return novo_evento


@router.get("/{evento_id}")
def obter_evento(evento_id: int):
    return {"evento_id": evento_id, "dados": "Detalhes do evento simulado"}
