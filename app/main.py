from fastapi import FastAPI
from app.core.database import engine
from app.models import models

app = FastAPI(
    title="Client Asset Manager API",
    description="API para gerenciamento de clientes e seus ativos",
    version="1.0.0",
)

@app.get("/")
def heath_check():
    return {"status": "online", "message": "Client Asset Manager API is running!"}