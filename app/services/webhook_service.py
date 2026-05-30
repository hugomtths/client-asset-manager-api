from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from app.models.webhook import WebhookEvent
from app.schemas.webhook import WebhookPayload
from app.core.exceptions import DuplicatedError, NotFoundError

def processar_webhook(db: Session, payload: WebhookPayload):
    evento_existente = db.query(WebhookEvent).filter(WebhookEvent.event_id == payload.event_id).first()

    if evento_existente:
        raise DuplicatedError(f"Evento de webhook já processado.")
    
    cliente = db.query(Cliente).filter(Cliente.cliente_email == payload.cliente_email).first()

    if not cliente:
        raise NotFoundError(f"Cliente não encontrado.")
    
    if cliente.valor_patrimonio >= 200000:
        cliente.prioridade = "prioridade_alta"
    else:
        cliente.prioridade = "prioridade_normal"

    cliente.status = "Processado"

    novo_evento = WebhookEvent(event_id=payload.event_id)

    db.add(novo_evento)
    db.commit()
    db.refresh(cliente)

    return cliente
    
