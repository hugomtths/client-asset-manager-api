from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class WebhookPayload(BaseModel):
    event_id: str = Field(..., description="ID único do evento do webhook")
    card_id: str = Field(..., description="ID do card no Pipefy")
    cliente_email: EmailStr = Field(..., description="Email do cliente")
    timestamp: datetime = Field(..., description="Data e hora do evento")