from pydantic import BaseModel


class EventoDB(BaseModel):
    id: int
    nome: str
    organizador_id: int
    audit_token: str


class EventoPublic(BaseModel):
    id: int
    nome: str


class EventoCreate(BaseModel):
    nome: str
    organizador: str


class Token(BaseModel):
    access_token: str
    token_type: str
