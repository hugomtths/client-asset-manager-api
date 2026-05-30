from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate
from app.core.exceptions import DuplicatedError

def criar_cliente(db: Session, cliente_in: ClienteCreate): 
    cliente_existente = db.query(Cliente).filter(Cliente.cliente_email == cliente_in.cliente_email).first()

    if cliente_existente:
        raise DuplicatedError(f"Email já cadastrado.")
    
    novo_cliente = Cliente(
        cliente_nome=cliente_in.cliente_nome,
        cliente_email=cliente_in.cliente_email,
        tipo_solicitacao=cliente_in.tipo_solicitacao,
        valor_patrimonio=cliente_in.valor_patrimonio,
        status="Aguardando Análise"
    )

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    return novo_cliente