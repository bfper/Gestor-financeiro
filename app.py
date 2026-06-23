"""
Aplicação Principal - Controle Financeiro com Dash
Desenvolvido com Python, Dash e Firebase
"""
import os
from datetime import datetime
import dash
import dash_bootstrap_components as dbc
from dash import dcc, html, callback, Input, Output, State
from flask import Flask

# Importações locais
from config import APP_NAME, EXTERNAL_STYLESHEETS, CORES, DEBUG
from pages.dashboard import criar_layout_dashboard
from pages.transactions import criar_layout_transacoes
from pages.analytics import criar_layout_analytics

# ========== CONFIGURAÇÃO DO SERVIDOR ==========
app = dash.Dash(
    __name__,
    external_stylesheets=EXTERNAL_STYLESHEETS + [dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    meta_tags=[
        {
            "name": "viewport",
            "content": "width=device-width, initial-scale=1"
        }
    ]
)

# Configurar para deploy
app.config.suppress_callback_exceptions = True
server = app.server

# ========== LAYOUT PRINCIPAL ==========
def criar_navbar():
    """Cria a barra de navegação"""
    return dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H2(f"💰 {APP_NAME}", className="mb-0")
                ], xs=12, md=6),
                dbc.Col([
                    dbc.Nav([
                        dbc.NavLink("Dashboard", href="/", active="exact",
                                   className="me-3"),
                        dbc.NavLink("Transações", href="/transacoes", active="exact",
                                   className="me-3"),
                        dbc.NavLink("Análises", href="/analytics", active="exact",
                                   className="me-3"),
                        dbc.Button("👤 Perfil", id="btn-perfil", 
                                  color="outline-primary", size="sm",
                                  className="me-2"),
                        dbc.Button("🚪 Sair", id="btn-sair", 
                                  color="danger", size="sm"),
                    ], navbar=True, className="ms-auto"),
                ], xs=12, md=6, className="text-end mt-3 mt-md-0"),
            ], align="center"),
        ], fluid=True),
        color="light",
        light=True,
        className="border-bottom mb-4",
        sticky="top",
    )

def criar_sidebar():
    """Cria a barra lateral"""
    return dbc.Offcanvas([
        html.H4("Menu", className="mb-4"),
        dbc.Nav([
            dbc.NavLink("📊 Dashboard", href="/", active="exact", class_name="mb-2"),
            dbc.NavLink("💳 Transações", href="/transacoes", active="exact", class_name="mb-2"),
            dbc.NavLink("📈 Análises", href="/analytics", active="exact", class_name="mb-2"),
            html.Hr(),
            dbc.NavLink("⚙️ Configurações", href="/config", active="exact", class_name="mb-2"),
            dbc.NavLink("❓ Ajuda", href="/ajuda", active="exact", class_name="mb-2"),
        ], vertical=True, pills=True),
    ], id="offcanvas-sidebar", title="Menu")

def criar_footer():
    """Cria o rodapé"""
    return dbc.Container([
        html.Hr(className="my-4"),
        dbc.Row([
            dbc.Col([
                html.P(
                    f"© {datetime.now().year} {APP_NAME} - Sistema de Controle Financeiro",
                    className="text-muted small mb-0"
                )
            ], xs=12, md=6),
            dbc.Col([
                html.P([
                    html.A("Privacidade", href="#", className="text-muted small me-3"),
                    html.A("Termos", href="#", className="text-muted small me-3"),
                    html.A("Contato", href="#", className="text-muted small"),
                ], className="text-end mb-0"),
            ], xs=12, md=6),
        ]),
    ], fluid=True, className="py-4")

# Layout Principal
app.layout = dbc.Container([
    dcc.Location(id="url", refresh=False),
    
    # Navbar
    criar_navbar(),
    
    # Conteúdo Principal
    dbc.Container([
        html.Div(id="page-content"),
    ], fluid=True, className="py-4"),
    
    # Footer
    criar_footer(),
    
    # Store para autenticação
    dcc.Store(id="store-usuario", storage_type="session"),
], fluid=True, style={"padding": "0"})

# ========== CALLBACKS ==========

@callback(
    Output("page-content", "children"),
    Input("url", "pathname"),
    State("store-usuario", "data"),
    prevent_initial_call=False
)
def renderizar_pagina(pathname, usuario_data):
    """Renderiza a página apropriada baseado na URL"""
    
    # Para desenvolvimento, não exigir autenticação
    # uid = usuario_data.get("uid") if usuario_data else "usuario_demo"
    uid = "usuario_demo"
    
    if pathname == "/" or pathname == "":
        return criar_layout_dashboard(uid)
    elif pathname == "/transacoes":
        return criar_layout_transacoes(uid)
    elif pathname == "/analytics":
        return criar_layout_analytics(uid)
    else:
        return dbc.Alert("❌ Página não encontrada (404)", color="danger", 
                        className="m-4")

# ========== PÁGINA DE LOGIN ==========
def criar_layout_login():
    """Layout de login"""
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H2(f"💰 {APP_NAME}", className="text-center mb-4"),
                        html.P("Bem-vindo! Faça login para continuar.",
                              className="text-center text-muted mb-4"),
                        
                        dbc.Form([
                            dbc.FloatingLabel([
                                dbc.Input(
                                    id="input-email-login",
                                    type="email",
                                    placeholder="seu@email.com",
                                ),
                                html.Label("Email"),
                            ], className="mb-3"),
                            
                            dbc.FloatingLabel([
                                dbc.Input(
                                    id="input-senha-login",
                                    type="password",
                                    placeholder="Sua Senha",
                                ),
                                html.Label("Senha"),
                            ], className="mb-3"),
                            
                            dbc.Button(
                                "🔓 Entrar",
                                id="btn-login",
                                color="primary",
                                size="lg",
                                className="w-100 mb-3"
                            ),
                            
                            html.Hr(),
                            
                            html.P(
                                "Não possui conta? ",
                                className="text-center"
                            ),
                            
                            dbc.Button(
                                "📝 Criar Conta",
                                id="btn-register",
                                color="secondary",
                                outline=True,
                                size="lg",
                                className="w-100"
                            ),
                        ]),
                        
                        html.Div(id="alerta-login", className="mt-3"),
                    ])
                ], style={"max-width": "400px"})
            ], xs=12, sm=8, md=6, lg=5, className="mx-auto mt-5")
        ])
    ], fluid=True, className="min-vh-100")

# ========== ARQUIVO .ENV EXEMPLO ==========
def criar_env_exemplo():
    """Cria um arquivo .env.example"""
    env_content = """# ========== CONFIGURAÇÕES GERAIS ==========
DEBUG=False
FLASK_ENV=production

# ========== FIREBASE ==========
FIREBASE_TYPE=service_account
FIREBASE_PROJECT_ID=seu-projeto-id
FIREBASE_PRIVATE_KEY_ID=sua-chave-id
FIREBASE_PRIVATE_KEY=sua-chave-privada-aqui
FIREBASE_CLIENT_EMAIL=seu-email@seu-projeto.iam.gserviceaccount.com
FIREBASE_CLIENT_ID=seu-cliente-id

# ========== PLAID (OPCIONAL - INTEGRAÇÃO COM BANCOS) ==========
PLAID_CLIENT_ID=seu-client-id
PLAID_SECRET=seu-secret
PLAID_ENV=sandbox

# ========== SEGURANÇA ==========
SECRET_KEY=sua-chave-secreta-aqui
"""
    return env_content

# ========== FUNÇÃO PARA VERIFICAR CONFIGURAÇÃO ==========
def verificar_configuracao():
    """Verifica se as variáveis de ambiente estão configuradas"""
    variáveis_necessárias = [
        "FIREBASE_PROJECT_ID",
        "FIREBASE_PRIVATE_KEY_ID",
        "FIREBASE_PRIVATE_KEY",
        "FIREBASE_CLIENT_EMAIL",
    ]
    
    configuracao_ok = True
    for var in variáveis_necessárias:
        if not os.getenv(var):
            print(f"⚠️  Aviso: {var} não está configurada")
            configuracao_ok = False
    
    return configuracao_ok

# ========== EXECUÇÃO ==========
if __name__ == "__main__":
    # Verificar configuração
    if not verificar_configuracao():
        print("\n📋 Por favor, configure suas variáveis de ambiente.")
        print("   Copie .env.example para .env e preencha as credenciais do Firebase.\n")
    
    # Executar aplicação
    port = int(os.getenv("PORT", 8050))
    app.run_server(
        debug=DEBUG,
        host="0.0.0.0",
        port=port,
        dev_tools_hot_reload=DEBUG,
        dev_tools_hot_reload_interval=3000,
    )
