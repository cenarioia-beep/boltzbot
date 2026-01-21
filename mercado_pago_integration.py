import requests
import uuid
import json

class MercadoPagoPix:
    def __init__(self, access_token):
        self.access_token = access_token
        self.base_url = "https://api.mercadopago.com/v1/payments"

    def create_pix_payment(self, amount, description="Pagamento de Créditos Lovable"):
        """
        Cria um pagamento Pix e retorna o QR Code (base64) e o código Copia e Cola.
        """
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "X-Idempotency-Key": str(uuid.uuid4())
        }

        payload = {
            "transaction_amount": float(amount),
            "description": description,
            "payment_method_id": "pix",
            "payer": {
                "email": "cliente@exemplo.com", # Email genérico pois o Discord não fornece o email do usuário facilmente
                "first_name": "Cliente",
                "last_name": "Discord",
                "identification": {
                    "type": "CPF",
                    "number": "00000000000" # CPF genérico para a API aceitar
                }
            }
        }

        try:
            response = requests.post(self.base_url, headers=headers, data=json.dumps(payload))
            response_data = response.json()

            if response.status_code == 201:
                point_of_interaction = response_data.get("point_of_interaction", {})
                transaction_data = point_of_interaction.get("transaction_data", {})
                
                qr_code_base64 = transaction_data.get("qr_code_base64")
                qr_code = transaction_data.get("qr_code")
                
                return {
                    "success": True,
                    "qr_code_base64": qr_code_base64,
                    "copy_paste": qr_code,
                    "payment_id": response_data.get("id")
                }
            else:
                return {
                    "success": False,
                    "error": response_data.get("message", "Erro desconhecido ao criar pagamento.")
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
