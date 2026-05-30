from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.exceptions import DuplicatedError, NotFoundError
from app.schemas.cliente import ClienteCreate, ClienteResponse
from app.schemas.webhook import WebhookPayload
from app.services import cliente_service
from app.services import webhook_service

from app.integrations.pipefy import PipefyIntegration

router = APIRouter()
pipefy = PipefyIntegration()

@router.post("/clientes", response_model=ClienteResponse, status_code=201)
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    try:
        novo_cliente = cliente_service.criar_cliente(db, cliente)

        pipefy.simular_criacao_card(
            nome=novo_cliente.cliente_nome,
            email=novo_cliente.cliente_email,
            tipo=novo_cliente.tipo_solicitacao,
            patrimonio=novo_cliente.valor_patrimonio
        )
        
        return novo_cliente
    except DuplicatedError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhooks", status_code=200)
def processar_webhook_pipefy(payload: WebhookPayload, db: Session = Depends(get_db)):
    try:
        cliente_atualizado = webhook_service.processar_webhook(db, payload)
        return {"message": "Webhook processado com sucesso", "cliente_id": cliente_atualizado.id}
    except DuplicatedError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))