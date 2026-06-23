"""
Integração com Plaid (Importação de Transações Bancárias)
Integra contas bancárias para importação automática de transações
"""
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import requests
from config import PLAID_CLIENT_ID, PLAID_SECRET, PLAID_ENV

class PlaidService:
    """Gerencia integração com Plaid para sincronização bancária"""
    
    def __init__(self):
        self.client_id = PLAID_CLIENT_ID
        self.secret = PLAID_SECRET
        self.environment = PLAID_ENV  # sandbox, development, production
        self.base_url = f"https://{PLAID_ENV}.plaid.com"
    
    def criar_link_token(self, user_id: str) -> Dict:
        """
        Cria um token de link para o cliente conectar suas contas
        Retorna um link que o usuário deve usar para conectar
        """
        try:
            response = requests.post(
                f"{self.base_url}/link/token/create",
                json={
                    "client_id": self.client_id,
                    "secret": self.secret,
                    "user": {
                        "client_user_id": user_id
                    },
                    "client_name": "Controle Financeiro",
                    "products": ["auth", "transactions"],
                    "country_codes": ["BR"],
                    "language": "pt-BR",
                    "account_filters": {
                        "depository": {
                            "account_subtypes": ["checking", "savings"]
                        }
                    }
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "sucesso": True,
                    "link_token": data.get("link_token"),
                    "expiration": data.get("expiration")
                }
            else:
                return {
                    "sucesso": False,
                    "mensagem": f"Erro Plaid: {response.status_code}"
                }
        
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def trocar_token_publico(self, public_token: str, user_id: str) -> Dict:
        """
        Troca o public_token por access_token
        O public_token é retornado pelo cliente após autenticação
        """
        try:
            response = requests.post(
                f"{self.base_url}/item/public_token/exchange",
                json={
                    "client_id": self.client_id,
                    "secret": self.secret,
                    "public_token": public_token
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                access_token = data.get("access_token")
                item_id = data.get("item_id")
                
                # Aqui você salvaria o access_token de forma segura no Firebase
                # junto com o user_id para futuras sincronizações
                
                return {
                    "sucesso": True,
                    "access_token": access_token,
                    "item_id": item_id,
                    "mensagem": "Conta conectada com sucesso"
                }
            else:
                return {
                    "sucesso": False,
                    "mensagem": f"Erro ao conectar conta: {response.status_code}"
                }
        
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_transacoes(self, access_token: str, 
                        data_inicio: datetime = None,
                        data_fim: datetime = None) -> Dict:
        """
        Obtém transações da conta conectada
        """
        if data_inicio is None:
            data_inicio = datetime.now() - timedelta(days=30)
        if data_fim is None:
            data_fim = datetime.now()
        
        try:
            transacoes = []
            cursor = None
            
            while True:
                payload = {
                    "client_id": self.client_id,
                    "secret": self.secret,
                    "access_token": access_token,
                    "start_date": data_inicio.strftime("%Y-%m-%d"),
                    "end_date": data_fim.strftime("%Y-%m-%d"),
                }
                
                if cursor:
                    payload["cursor"] = cursor
                
                response = requests.post(
                    f"{self.base_url}/transactions/sync",
                    json=payload
                )
                
                if response.status_code != 200:
                    return {
                        "sucesso": False,
                        "mensagem": f"Erro ao obter transações: {response.status_code}"
                    }
                
                data = response.json()
                
                # Adicionar transações
                for tx in data.get("added", []):
                    transacao = self._transformar_transacao(tx)
                    transacoes.append(transacao)
                
                # Processar removidas se necessário
                for tx_id in data.get("removed", []):
                    pass  # Aqui você poderia deletar no Firebase
                
                # Modificadas
                for tx in data.get("modified", []):
                    transacao = self._transformar_transacao(tx)
                    transacoes.append(transacao)
                
                cursor = data.get("next_cursor")
                if not cursor:
                    break
            
            return {
                "sucesso": True,
                "total": len(transacoes),
                "transacoes": transacoes
            }
        
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def _transformar_transacao(self, tx_plaid: Dict) -> Dict:
        """
        Transforma transação do Plaid para formato da aplicação
        """
        
        # Determinar se é entrada ou saída
        tipo = "entrada" if tx_plaid.get("amount", 0) < 0 else "saida"
        
        # Mapear categorias Plaid para categorias da aplicação
        categoria = self._mapear_categoria(tx_plaid.get("personal_finance_category", {}))
        
        return {
            "plaid_id": tx_plaid.get("transaction_id"),
            "descricao": tx_plaid.get("name", "Transação"),
            "valor": abs(tx_plaid.get("amount", 0)),
            "tipo": tipo,
            "categoria": categoria,
            "data": datetime.fromisoformat(tx_plaid.get("date")).date(),
            "conta": tx_plaid.get("account_id"),
            "merchant": tx_plaid.get("merchant_name"),
            "notas": tx_plaid.get("original_description"),
            "source": "plaid",
            "sincroniizada_em": datetime.now(),
        }
    
    def _mapear_categoria(self, pfc: Dict) -> str:
        """
        Mapeia categorias Plaid para categorias da aplicação
        """
        main = pfc.get("primary", "")
        detailed = pfc.get("detailed", "")
        
        mapeamento = {
            # Alimentação
            "FOOD_AND_DRINK": "Alimentação",
            "RESTAURANTS": "Alimentação",
            "GROCERIES": "Alimentação",
            "FOOD_DELIVERY": "Alimentação",
            
            # Transporte
            "TRANSPORTATION": "Transporte",
            "TAXI_RIDESHARE": "Transporte",
            "PARKING": "Transporte",
            "GAS_STATIONS": "Transporte",
            "PUBLIC_TRANSIT": "Transporte",
            "FLIGHTS": "Transporte",
            "TOLLS": "Transporte",
            
            # Saúde
            "HEALTH": "Saúde",
            "HEALTHCARE": "Saúde",
            "DOCTORS": "Saúde",
            "PHARMACIES": "Saúde",
            "DENTAL": "Saúde",
            "VISION_CARE": "Saúde",
            
            # Entretenimento
            "ENTERTAINMENT": "Entretenimento",
            "MOVIES_THEATERS": "Entretenimento",
            "ARTS_CULTURE": "Entretenimento",
            "GAMING": "Entretenimento",
            "SPORTS": "Entretenimento",
            "GYMS_MEMBERSHIPS": "Entretenimento",
            
            # Educação
            "EDUCATION": "Educação",
            "BOOKS": "Educação",
            "EDUCATION_SUPPLIES": "Educação",
            "TUITION": "Educação",
            
            # Casa
            "HOUSING": "Casa",
            "HOME_IMPROVEMENT": "Casa",
            "UTILITIES": "Utilidades",
            "FURNISHINGS": "Casa",
            
            # Vestuário
            "CLOTHING": "Vestuário",
            "SHOPPING": "Vestuário",
            "ACCESSORIES": "Vestuário",
            
            # Investimentos
            "INVESTMENT": "Investimentos",
            "FINANCIAL": "Investimentos",
            
            # Transferências/Outros
            "TRANSFER": "Outro",
            "FEES": "Outro",
            "BANK_FEES": "Outro",
        }
        
        return mapeamento.get(main, "Outro")
    
    def obter_contas(self, access_token: str) -> Dict:
        """
        Obtém informações das contas conectadas
        """
        try:
            response = requests.post(
                f"{self.base_url}/accounts/get",
                json={
                    "client_id": self.client_id,
                    "secret": self.secret,
                    "access_token": access_token,
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                contas = []
                
                for account in data.get("accounts", []):
                    contas.append({
                        "id": account.get("account_id"),
                        "nome": account.get("name"),
                        "tipo": account.get("subtype"),
                        "saldo": account.get("balances", {}).get("current"),
                        "disponivel": account.get("balances", {}).get("available"),
                    })
                
                return {"sucesso": True, "contas": contas}
            else:
                return {
                    "sucesso": False,
                    "mensagem": f"Erro ao obter contas: {response.status_code}"
                }
        
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def sincronizar_transacoes(self, uid: str, access_token: str, 
                              firebase_service) -> Dict:
        """
        Sincroniza todas as transações da conta para Firebase
        """
        try:
            # Obter transações do Plaid
            resultado = self.obter_transacoes(access_token)
            
            if not resultado.get("sucesso"):
                return resultado
            
            transacoes = resultado.get("transacoes", [])
            sincronizadas = 0
            erros = 0
            
            for tx in transacoes:
                # Verificar se já existe
                # ... (aqui você verificaria se a transação já foi sincronizada)
                
                # Adicionar ao Firebase
                resultado_add = firebase_service.adicionar_transacao(uid, tx)
                
                if resultado_add.get("sucesso"):
                    sincronizadas += 1
                else:
                    erros += 1
            
            return {
                "sucesso": True,
                "sincronizadas": sincronizadas,
                "erros": erros,
                "total": len(transacoes),
                "mensagem": f"{sincronizadas} transações sincronizadas com sucesso"
            }
        
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}

# ========== EXEMPLO DE USO ==========
"""
# No seu app.py, você pode adicionar um callback para:

@callback(
    Output("alerta-plaid", "children"),
    Input("btn-conectar-plaid", "n_clicks"),
    State("store-usuario", "data"),
    prevent_initial_call=True
)
def conectar_plaid(n_clicks, usuario_data):
    '''Conecta uma nova conta bancária'''
    
    if not usuario_data:
        return dbc.Alert("Faça login primeiro", color="danger")
    
    uid = usuario_data.get("uid")
    plaid_service = PlaidService()
    
    resultado = plaid_service.criar_link_token(uid)
    
    if resultado.get("sucesso"):
        # Redirecionar para link Plaid
        # (implementação específica depende do seu frontend)
        return dbc.Alert("Link criado! Você será redirecionado...", color="success")
    else:
        return dbc.Alert(f"Erro: {resultado.get('mensagem')}", color="danger")
"""
