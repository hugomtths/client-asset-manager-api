from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class ClienteCreate(BaseModel):
    cliente_nome: str = Field(..., min_length=2, description="Nome do cliente")
    cliente_email: EmailStr = Field(..., description="Email do cliente")
    tipo_solicitacao: str = Field(..., min_length=2, description="Tipo de solicitação")
    valor_patrimonio: float = Field(..., ge=0, description="Valor do patrimônio investido")

class ClienteResponse(BaseModel):
    id: int
    cliente_nome: str
    cliente_email: EmailStr
    status: str
    prioridade: Optional[str] = None

    class Config:
        from_attributes = True

class WebhookPayload(BaseModel):
    event_id: str = Field(..., description="ID único do evento do webhook")
    card_id: str = Field(..., description="ID do card no Pipefy")
    cliente_email: EmailStr = Field(..., description="Email do cliente")
    timestamp: datetime = Field(..., description="Data e hora do evento")