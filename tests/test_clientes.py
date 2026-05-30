def test_criar_cliente_patrimonio_alto(client):
    response = client.post(
        "/clientes",
        json={
            "cliente_nome": "Cliente Alta Prioridade",
            "cliente_email": "rico@teste.com",
            "tipo_solicitacao": "Investimento",
            "valor_patrimonio": 300000.0
        }
    )
    assert response.status_code == 201
    assert response.json()["cliente_nome"] == "Cliente Alta Prioridade"
    assert response.json()["id"] is not None 

def test_criar_cliente_patrimonio_normal(client):
    response = client.post(
        "/clientes",
        json={
            "cliente_nome": "Cliente Normal",
            "cliente_email": "normal@teste.com",
            "tipo_solicitacao": "Dúvida",
            "valor_patrimonio": 50000.0 
        }
    )
    assert response.status_code == 201
    assert response.json()["id"] is not None