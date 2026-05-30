from fastapi import FastAPI
from app.api.routers import router

app = FastAPI(
    title="Client Asset Manager API - Pipefy Integration",
    description="API para gerenciamento de clientes e webhooks",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def health_check():
    return {"status": "online", "message": "API rodando!"}