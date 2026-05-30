def test_processar_webhook_prioridade_alta(client):
    response = client.post(
        "/webhooks",
        json={
            "event_id": "evento-100",
            "card_id": "card-1",
            "cliente_email": "rico@teste.com", 
            "timestamp": "2023-10-27T10:00:00Z"
        }
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Webhook processado com sucesso"

def test_processar_webhook_prioridade_normal(client):
    response = client.post(
        "/webhooks",
        json={
            "event_id": "evento-101",
            "card_id": "card-2",
            "cliente_email": "normal@teste.com",
            "timestamp": "2023-10-27T10:00:00Z"
        }
    )
    assert response.status_code == 200
    assert response.json()["message"] == "Webhook processado com sucesso"

def test_idempotencia_webhook_bloqueio(client):
    response = client.post(
        "/webhooks",
        json={
            "event_id": "evento-100", 
            "card_id": "card-1",
            "cliente_email": "rico@teste.com",
            "timestamp": "2023-10-27T10:05:00Z"
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Evento de webhook já processado."