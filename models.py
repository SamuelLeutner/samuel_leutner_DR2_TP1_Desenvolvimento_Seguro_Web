from pydantic import BaseModel, ConfigDict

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

    model_config = ConfigDict(extra="forbid")


class Token(BaseModel):
    access_token: str
    token_type: str
