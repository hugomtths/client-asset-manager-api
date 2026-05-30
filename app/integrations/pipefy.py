import httpx
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class PipefyIntegration:
    def __init__(self, token: str = "simulated_token"):
        self.url = "https://api.pipefy.com/graphql"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        self.pipe_id = "1234567" 

    def _build_create_card_mutation(self, nome: str, email: str, tipo: str, patrimonio: float) -> Dict[str, Any]:
        mutation = """
        mutation CreateCard($pipe_id: ID!, $nome: String!, $email: String!, $tipo: String!, $patrimonio: String!) {
          createCard(
            input: {
              pipe_id: $pipe_id
              fields_attributes: [
                {field_id: "nome", field_value: $nome}
                {field_id: "email", field_value: $email}
                {field_id: "tipo_de_solicitacao", field_value: $tipo}
                {field_id: "valor_do_patrimonio", field_value: $patrimonio}
              ]
            }
          ) {
            card {
              id
              title
            }
          }
        }
        """
        variables = {
            "pipe_id": self.pipe_id,
            "nome": nome,
            "email": email,
            "tipo": tipo,
            "patrimonio": str(patrimonio)
        }
        
        return {"query": mutation, "variables": variables}

    def simular_criacao_card(self, nome: str, email: str, tipo: str, patrimonio: float) -> bool:
       
        payload = self._build_create_card_mutation(nome, email, tipo, patrimonio)
        
        logger.warning(f"SIMULAÇÃO - Enviando payload para o Pipefy: {payload}")
        
        return True
    
    def _build_update_card_field_mutation(self, card_id: str, field_id: str, new_value: str) -> Dict[str, Any]:
        mutation = """
        mutation UpdateCardField($card_id: ID!, $field_id: ID!, $new_value: String!) {
          updateCardField(
            input: {
              card_id: $card_id
              field_id: $field_id
              new_value: $new_value
            }
          ) {
            card {
              id
            }
          }
        }
        """
        variables = {
            "card_id": card_id,
            "field_id": field_id,
            "new_value": str(new_value)
        }
        
        return {"query": mutation, "variables": variables}

    def simular_atualizacao_card(self, card_id: str, field_id: str, new_value: str) -> bool:
        payload = self._build_update_card_field_mutation(card_id, field_id, new_value)
        logger.warning(f"SIMULAÇÃO - Enviando payload para o Pipefy (Update): {payload}")
        return True