"""
Configuração da aplicação
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ========== CONFIGURAÇÕES GERAIS ==========
APP_NAME = "Controle Financeiro"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
EXTERNAL_STYLESHEETS = [
    "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap"
]

# ========== CONFIGURAÇÕES FIREBASE ==========
FIREBASE_CONFIG = {
    "type": os.getenv("FIREBASE_TYPE", "service_account"),
    "project_id": os.getenv("FIREBASE_PROJECT_ID"),
    "private_key_id": os.getenv("FIREBASE_PRIVATE_KEY_ID"),
    "private_key": os.getenv("FIREBASE_PRIVATE_KEY", "").replace("\\n", "\n"),
    "client_email": os.getenv("FIREBASE_CLIENT_EMAIL"),
    "client_id": os.getenv("FIREBASE_CLIENT_ID"),
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
}

# ========== CONFIGURAÇÕES DE MOEDA ==========
MOEDA = "BRL"
SIMBOLO_MOEDA = "R$"
CASAS_DECIMAIS = 2

# ========== CATEGORIAS PADRÃO ==========
CATEGORIAS_ENTRADA = [
    "Salário",
    "Freelance",
    "Investimentos",
    "Devolução",
    "Bônus",
    "Outro",
]

CATEGORIAS_SAIDA = [
    "Alimentação",
    "Transporte",
    "Saúde",
    "Educação",
    "Entretenimento",
    "Utilidades",
    "Vestuário",
    "Casa",
    "Investimentos",
    "Dívidas",
    "Impostos",
    "Assinaturas",
    "Outro",
]

# ========== INTEGRAÇÃO COM PLAID (BANCOS) ==========
PLAID_CLIENT_ID = os.getenv("PLAID_CLIENT_ID")
PLAID_SECRET = os.getenv("PLAID_SECRET")
PLAID_ENV = os.getenv("PLAID_ENV", "sandbox")  # sandbox, development, production

# ========== CONFIGURAÇÕES DE SEGURANÇA ==========
SENHA_MIN_LENGTH = 8
SESSION_TIMEOUT = 3600  # 1 hora em segundos

# ========== CORES DA APLICAÇÃO ==========
CORES = {
    "entrada": "#10b981",      # Verde
    "saida": "#ef4444",         # Vermelho
    "neutro": "#8b5cf6",       # Roxo
    "primaria": "#3b82f6",     # Azul
    "secundaria": "#64748b",   # Cinza
    "fundo": "#f8fafc",        # Branco sujo
    "texto": "#0f172a",        # Preto sujo
}

# ========== PAGINAÇÃO ==========
ITEMS_PER_PAGE = 20
