from pydantic import BaseModel, EmailStr, Field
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