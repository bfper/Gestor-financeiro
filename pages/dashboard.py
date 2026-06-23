"""
Página de Dashboard Principal
"""
from datetime import datetime, timedelta
import dash_bootstrap_components as dbc
from dash import html, dcc, callback, Input, Output, State
import plotly.graph_objs as go
import plotly.express as px
from config import CORES, CATEGORIAS_ENTRADA, CATEGORIAS_SAIDA, SIMBOLO_MOEDA
from utils import (
    FirebaseService,
    formatar_moeda,
    formatar_data,
    obter_nome_mes,
    agrupar_por_categoria,
)

def criar_layout_dashboard(uid: str):
    """Cria o layout do dashboard"""
    return dbc.Container([
        dcc.Interval(id="intervalo-dashboard", interval=60000, n_intervals=0),
        
        # Header
        dbc.Row([
            dbc.Col([
                html.H1("Dashboard Financeiro", className="mb-2"),
                html.P("Bem-vindo ao seu controle financeiro pessoal", 
                       className="text-muted mb-4"),
            ], xs=12)
        ], className="mb-4"),
        
        # Seletor de Período
        dbc.Row([
            dbc.Col([
                dbc.ButtonGroup([
                    dbc.Button("← Anterior", id="btn-mes-anterior", 
                              color="outline-primary", size="sm"),
                    dbc.Button(id="label-mes-atual", color="light", 
                              disabled=True, size="sm"),
                    dbc.Button("Próximo →", id="btn-mes-proximo", 
                              color="outline-primary", size="sm"),
                ], className="me-2"),
                dbc.Button("Este Mês", id="btn-mes-atual-real", 
                          color="primary", size="sm"),
            ], xs=12, sm=8, className="mb-4"),
        ]),
        
        # Cartões de Resumo
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("ENTRADAS", className="text-muted mb-2"),
                        html.H3(id="card-entrada", children="R$ 0,00",
                               style={"color": CORES["entrada"]}),
                        html.Small("Total de recebimentos", 
                                  className="text-muted"),
                    ])
                ], className="h-100")
            ], xs=12, sm=6, md=3, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("SAÍDAS", className="text-muted mb-2"),
                        html.H3(id="card-saida", children="R$ 0,00",
                               style={"color": CORES["saida"]}),
                        html.Small("Total de despesas", className="text-muted"),
                    ])
                ], className="h-100")
            ], xs=12, sm=6, md=3, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("SALDO", className="text-muted mb-2"),
                        html.H3(id="card-saldo", children="R$ 0,00",
                               style={"color": CORES["primaria"]}),
                        html.Small("Diferença entre entradas e saídas", 
                                  className="text-muted"),
                    ])
                ], className="h-100")
            ], xs=12, sm=6, md=3, className="mb-4"),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("ECONOMIA", className="text-muted mb-2"),
                        html.H3(id="card-economia", children="0%",
                               style={"color": CORES["neutro"]}),
                        html.Small("% de economia em relação à entrada", 
                                  className="text-muted"),
                    ])
                ], className="h-100")
            ], xs=12, sm=6, md=3, className="mb-4"),
        ], className="mb-4"),
        
        # Gráficos
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Distribuição de Despesas por Categoria"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-pizza-despesas", 
                                     style={"height": "400px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12, md=6),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Distribuição de Entradas por Categoria"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-pizza-entradas",
                                     style={"height": "400px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12, md=6),
        ], className="mb-4"),
        
        # Gráfico de Tendência
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Evolução Mensal"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-tendencia",
                                     style={"height": "300px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12)
        ]),
        
        # Transações Recentes
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Transações Recentes"),
                    dbc.CardBody([
                        dcc.Loading([
                            html.Div(id="tabela-transacoes-recentes")
                        ], type="default")
                    ])
                ])
            ], xs=12)
        ]),
        
        # Store para armazenar dados temporários
        dcc.Store(id="store-dados-dashboard"),
        dcc.Store(id="store-mes-ano", data={
            "mes": datetime.now().month,
            "ano": datetime.now().year
        }),
    ], fluid=True, className="p-4")

@callback(
    Output("store-mes-ano", "data"),
    Input("btn-mes-anterior", "n_clicks"),
    Input("btn-mes-proximo", "n_clicks"),
    Input("btn-mes-atual-real", "n_clicks"),
    State("store-mes-ano", "data"),
    prevent_initial_call=False
)
def atualizar_mes_ano(n_anterior, n_proximo, n_atual, data_atual):
    """Atualiza o mês e ano selecionado"""
    if not data_atual:
        data_atual = {"mes": datetime.now().month, "ano": datetime.now().year}
    
    mes = data_atual.get("mes", datetime.now().month)
    ano = data_atual.get("ano", datetime.now().year)
    
    # Lógica para determinar qual botão foi clicado
    # (simplificado para demonstração)
    
    return {"mes": mes, "ano": ano}

@callback(
    [
        Output("label-mes-atual", "children"),
        Output("card-entrada", "children"),
        Output("card-saida", "children"),
        Output("card-saldo", "children"),
        Output("card-economia", "children"),
        Output("grafico-pizza-despesas", "figure"),
        Output("grafico-pizza-entradas", "figure"),
        Output("grafico-tendencia", "figure"),
        Output("tabela-transacoes-recentes", "children"),
    ],
    Input("intervalo-dashboard", "n_intervals"),
    Input("store-mes-ano", "data"),
    State("store-mes-ano", "data"),
    prevent_initial_call=False
)
def atualizar_dashboard(n_intervals, mes_ano_data, store_data):
    """Atualiza todos os dados do dashboard"""
    
    if not mes_ano_data:
        mes_ano_data = {
            "mes": datetime.now().month,
            "ano": datetime.now().year
        }
    
    mes = mes_ano_data.get("mes", datetime.now().month)
    ano = mes_ano_data.get("ano", datetime.now().year)
    
    # Aqui você chamaria a API Firebase para obter dados reais
    # Por enquanto, vamos usar dados de exemplo
    
    # Label do mês
    label = f"{obter_nome_mes(mes)} de {ano}"
    
    # Dados de exemplo
    entrada_total = 5000.00
    saida_total = 2500.00
    saldo = entrada_total - saida_total
    economia = (saldo / entrada_total * 100) if entrada_total > 0 else 0
    
    # Gráficos de pizza
    despesas_por_categoria = {
        "Alimentação": 800,
        "Transporte": 450,
        "Saúde": 300,
        "Outros": 950,
    }
    
    fig_pizza_despesas = go.Figure(
        data=[go.Pie(
            labels=list(despesas_por_categoria.keys()),
            values=list(despesas_por_categoria.values()),
            marker=dict(colors=[CORES["saida"], CORES["primaria"], 
                               CORES["neutro"], CORES["secundaria"]])
        )],
        layout=dict(showlegend=True, height=400)
    )
    
    entradas_por_categoria = {
        "Salário": 5000,
    }
    
    fig_pizza_entradas = go.Figure(
        data=[go.Pie(
            labels=list(entradas_por_categoria.keys()),
            values=list(entradas_por_categoria.values()),
            marker=dict(colors=[CORES["entrada"]])
        )],
        layout=dict(showlegend=True, height=400)
    )
    
    # Gráfico de tendência
    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"]
    entradas = [5000, 5000, 5000, 5000, 5000, 5000]
    saidas = [2000, 2200, 2100, 2500, 2300, 2500]
    
    fig_tendencia = go.Figure()
    fig_tendencia.add_trace(go.Scatter(
        x=meses, y=entradas,
        mode='lines+markers',
        name='Entradas',
        line=dict(color=CORES["entrada"], width=2),
        marker=dict(size=8)
    ))
    fig_tendencia.add_trace(go.Scatter(
        x=meses, y=saidas,
        mode='lines+markers',
        name='Saídas',
        line=dict(color=CORES["saida"], width=2),
        marker=dict(size=8)
    ))
    fig_tendencia.update_layout(
        height=300,
        hovermode='x unified',
        plot_bgcolor="rgba(240, 245, 250, 0.5)",
        paper_bgcolor="white"
    )
    
    # Tabela de transações recentes
    transacoes_recentes = [
        {"data": "23/06/2024", "descricao": "Salário", "categoria": "Salário", 
         "valor": "R$ 5.000,00", "tipo": "entrada"},
        {"data": "21/06/2024", "descricao": "Mercado", "categoria": "Alimentação",
         "valor": "-R$ 250,00", "tipo": "saida"},
        {"data": "20/06/2024", "descricao": "Uber", "categoria": "Transporte",
         "valor": "-R$ 45,00", "tipo": "saida"},
    ]
    
    tabela = dbc.Table([
        html.Thead(
            html.Tr([
                html.Th("Data"),
                html.Th("Descrição"),
                html.Th("Categoria"),
                html.Th("Valor"),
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
            ]) for t in transacoes_recentes
        ])
    ], striped=True, bordered=True, hover=True, responsive=True)
    
    return (
        label,
        formatar_moeda(entrada_total),
        formatar_moeda(saida_total),
        formatar_moeda(saldo),
        f"{economia:.1f}%",
        fig_pizza_despesas,
        fig_pizza_entradas,
        fig_tendencia,
        tabela,
    )
