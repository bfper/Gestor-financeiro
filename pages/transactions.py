"""
Página de Gerenciamento de Transações
"""
from datetime import datetime
import dash_bootstrap_components as dbc
from dash import html, dcc, callback, Input, Output, State, ALL
import pandas as pd
from config import CORES, CATEGORIAS_ENTRADA, CATEGORIAS_SAIDA
from utils import FirebaseService, formatar_moeda, validar_transacao

def criar_layout_transacoes(uid: str):
    """Cria o layout da página de transações"""
    return dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                html.H1("Gerenciador de Transações", className="mb-2"),
                html.P("Adicione, edite e analise suas transações", 
                       className="text-muted mb-4"),
            ], xs=12)
        ], className="mb-4"),
        
        # Nova Transação
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Nova Transação")),
                    dbc.CardBody([
                        # Tipo de Transação
                        dbc.Row([
                            dbc.Col([
                                html.Label("Tipo de Transação:", 
                                         className="fw-bold"),
                                dbc.RadioItems(
                                    id="radio-tipo-transacao",
                                    options=[
                                        {"label": " 📥 Entrada", "value": "entrada"},
                                        {"label": " 📤 Saída", "value": "saida"},
                                    ],
                                    value="saida",
                                    inline=True,
                                    className="mb-3"
                                ),
                            ], xs=12, md=6),
                            
                            dbc.Col([
                                html.Label("Valor:", className="fw-bold"),
                                dbc.InputGroup([
                                    dbc.InputGroupText(CORES),
                                    dbc.Input(
                                        id="input-valor",
                                        type="number",
                                        placeholder="0.00",
                                        step=0.01,
                                        min=0,
                                        className="text-end"
                                    ),
                                ], className="mb-3"),
                            ], xs=12, md=6),
                        ]),
                        
                        # Descrição
                        dbc.Row([
                            dbc.Col([
                                html.Label("Descrição:", className="fw-bold"),
                                dbc.Input(
                                    id="input-descricao",
                                    type="text",
                                    placeholder="Ex: Salário, Mercado, Uber...",
                                    className="mb-3"
                                ),
                            ], xs=12),
                        ]),
                        
                        # Categoria
                        dbc.Row([
                            dbc.Col([
                                html.Label("Categoria:", className="fw-bold"),
                                dcc.Dropdown(
                                    id="dropdown-categoria",
                                    options=[
                                        {"label": cat, "value": cat} 
                                        for cat in CATEGORIAS_SAIDA
                                    ],
                                    placeholder="Selecione a categoria",
                                    className="mb-3"
                                ),
                            ], xs=12, md=6),
                            
                            dbc.Col([
                                html.Label("Data:", className="fw-bold"),
                                dcc.DatePickerSingle(
                                    id="datepicker-transacao",
                                    date=datetime.now().date(),
                                    display_format="DD/MM/YYYY",
                                    style={"width": "100%"},
                                ),
                            ], xs=12, md=6, className="mb-3"),
                        ]),
                        
                        # Notas
                        dbc.Row([
                            dbc.Col([
                                html.Label("Notas (opcional):", className="fw-bold"),
                                dbc.Textarea(
                                    id="textarea-notas",
                                    placeholder="Adicione notas sobre esta transação...",
                                    rows=3,
                                    className="mb-3"
                                ),
                            ], xs=12),
                        ]),
                        
                        # Alertas
                        html.Div(id="alerta-transacao", className="mb-3"),
                        
                        # Botões
                        dbc.Row([
                            dbc.Col([
                                dbc.Button(
                                    "💾 Salvar Transação",
                                    id="btn-salvar-transacao",
                                    color="success",
                                    size="lg",
                                    className="w-100"
                                ),
                            ], xs=12, md=6),
                            dbc.Col([
                                dbc.Button(
                                    "🔄 Limpar Formulário",
                                    id="btn-limpar-transacao",
                                    color="secondary",
                                    outline=True,
                                    size="lg",
                                    className="w-100"
                                ),
                            ], xs=12, md=6),
                        ]),
                    ])
                ], className="mb-4")
            ], xs=12)
        ], className="mb-4"),
        
        # Filtros
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Filtros")),
                    dbc.CardBody([
                        dbc.Row([
                            dbc.Col([
                                html.Label("Tipo:", className="fw-bold"),
                                dcc.Dropdown(
                                    id="filtro-tipo",
                                    options=[
                                        {"label": "Todos", "value": "todos"},
                                        {"label": "Entradas", "value": "entrada"},
                                        {"label": "Saídas", "value": "saida"},
                                    ],
                                    value="todos",
                                ),
                            ], xs=12, md=3),
                            
                            dbc.Col([
                                html.Label("Categoria:", className="fw-bold"),
                                dcc.Dropdown(
                                    id="filtro-categoria",
                                    placeholder="Selecione...",
                                ),
                            ], xs=12, md=3),
                            
                            dbc.Col([
                                html.Label("Data Início:", className="fw-bold"),
                                dcc.DatePickerSingle(
                                    id="filtro-data-inicio",
                                    date=None,
                                    display_format="DD/MM/YYYY",
                                ),
                            ], xs=12, md=3),
                            
                            dbc.Col([
                                html.Label("Data Fim:", className="fw-bold"),
                                dcc.DatePickerSingle(
                                    id="filtro-data-fim",
                                    date=None,
                                    display_format="DD/MM/YYYY",
                                ),
                            ], xs=12, md=3),
                        ]),
                        
                        dbc.Row([
                            dbc.Col([
                                dbc.Button(
                                    "🔍 Aplicar Filtros",
                                    id="btn-aplicar-filtros",
                                    color="primary",
                                    className="mt-3 w-100"
                                ),
                            ], xs=12, md=6),
                            dbc.Col([
                                dbc.Button(
                                    "🔄 Limpar Filtros",
                                    id="btn-limpar-filtros",
                                    color="secondary",
                                    outline=True,
                                    className="mt-3 w-100"
                                ),
                            ], xs=12, md=6),
                        ]),
                    ])
                ])
            ], xs=12, className="mb-4")
        ]),
        
        # Tabela de Transações
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Histórico de Transações")),
                    dbc.CardBody([
                        dcc.Loading([
                            html.Div(id="tabela-transacoes")
                        ], type="default")
                    ])
                ])
            ], xs=12)
        ]),
        
        # Store para dados
        dcc.Store(id="store-transacoes"),
    ], fluid=True, className="p-4")

@callback(
    Output("alerta-transacao", "children"),
    Output("input-descricao", "value"),
    Output("input-valor", "value"),
    Output("textarea-notas", "value"),
    Input("btn-salvar-transacao", "n_clicks"),
    Input("btn-limpar-transacao", "n_clicks"),
    State("radio-tipo-transacao", "value"),
    State("input-valor", "value"),
    State("input-descricao", "value"),
    State("dropdown-categoria", "value"),
    State("datepicker-transacao", "date"),
    State("textarea-notas", "value"),
    prevent_initial_call=True
)
def salvar_transacao(n_salvar, n_limpar, tipo, valor, descricao, categoria, data, notas):
    """Salva uma nova transação"""
    
    from dash import callback_context
    
    if not callback_context.triggered:
        return None, "", None, ""
    
    button_id = callback_context.triggered[0]["prop_id"].split(".")[0]
    
    if button_id == "btn-limpar-transacao":
        return dbc.Alert("Formulário limpo!", color="info", dismissable=True), "", None, ""
    
    if button_id == "btn-salvar-transacao":
        # Validar transação
        transacao = {
            "tipo": tipo,
            "valor": valor,
            "descricao": descricao,
            "categoria": categoria,
            "data": data,
            "notas": notas,
        }
        
        valido, mensagem = validar_transacao(transacao)
        
        if not valido:
            return dbc.Alert(f"❌ {mensagem}", color="danger", dismissable=True), \
                   descricao, valor, notas
        
        # Aqui você chamaria a API Firebase para salvar
        # firebase_service = FirebaseService()
        # resultado = firebase_service.adicionar_transacao(uid, transacao)
        
        return dbc.Alert("✅ Transação salva com sucesso!", color="success", dismissable=True), \
               "", None, ""
    
    return None, descricao, valor, notas

@callback(
    Output("tabela-transacoes", "children"),
    Input("btn-aplicar-filtros", "n_clicks"),
    Input("btn-limpar-filtros", "n_clicks"),
    State("filtro-tipo", "value"),
    State("filtro-categoria", "value"),
    prevent_initial_call=False
)
def atualizar_tabela_transacoes(n_aplicar, n_limpar, tipo_filtro, categoria_filtro):
    """Atualiza a tabela de transações com os filtros aplicados"""
    
    # Dados de exemplo
    transacoes = [
        {"data": "23/06/2024", "descricao": "Salário", "categoria": "Salário",
         "valor": "R$ 5.000,00", "tipo": "entrada"},
        {"data": "21/06/2024", "descricao": "Mercado", "categoria": "Alimentação",
         "valor": "R$ 250,00", "tipo": "saida"},
        {"data": "20/06/2024", "descricao": "Uber", "categoria": "Transporte",
         "valor": "R$ 45,00", "tipo": "saida"},
    ]
    
    # Aplicar filtros
    if tipo_filtro and tipo_filtro != "todos":
        transacoes = [t for t in transacoes if t["tipo"] == tipo_filtro]
    
    if categoria_filtro:
        transacoes = [t for t in transacoes if t["categoria"] == categoria_filtro]
    
    # Criar tabela
    tabela = dbc.Table([
        html.Thead(
            html.Tr([
                html.Th("Data"),
                html.Th("Descrição"),
                html.Th("Categoria"),
                html.Th("Valor"),
                html.Th("Ações"),
            ])
        ),
        html.Tbody([
            html.Tr([
                html.Td(t["data"]),
                html.Td(t["descricao"]),
                html.Td(t["categoria"]),
                html.Td(
                    t["valor"],
                    style={"color": CORES["entrada"] if t["tipo"] == "entrada" else CORES["saida"]}
                ),
                html.Td([
                    dbc.Button("✏️ Editar", size="sm", color="warning", className="me-2"),
                    dbc.Button("🗑️ Deletar", size="sm", color="danger"),
                ]),
            ]) for t in transacoes
        ])
    ], striped=True, bordered=True, hover=True, responsive=True)
    
    return tabela
