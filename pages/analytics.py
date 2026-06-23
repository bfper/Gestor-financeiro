"""
Página de Análises e Relatórios
"""
from datetime import datetime, timedelta
import dash_bootstrap_components as dbc
from dash import html, dcc, callback, Input, Output, State
import plotly.graph_objs as go
from config import CORES

def criar_layout_analytics(uid: str):
    """Cria o layout da página de análises"""
    return dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                html.H1("Análises e Relatórios", className="mb-2"),
                html.P("Visualize suas finanças em detalhes", 
                       className="text-muted mb-4"),
            ], xs=12)
        ], className="mb-4"),
        
        # Seletor de Período
        dbc.Row([
            dbc.Col([
                html.Label("Período de Análise:", className="fw-bold mb-2"),
                dcc.Dropdown(
                    id="dropdown-periodo-analytics",
                    options=[
                        {"label": "Últimos 30 dias", "value": "30d"},
                        {"label": "Últimos 3 meses", "value": "3m"},
                        {"label": "Últimos 6 meses", "value": "6m"},
                        {"label": "Último ano", "value": "1y"},
                        {"label": "Personalizado", "value": "custom"},
                    ],
                    value="30d",
                ),
            ], xs=12, md=3, className="mb-4"),
            
            dbc.Col([
                dbc.Button(
                    "📊 Gerar Relatório",
                    id="btn-gerar-relatorio",
                    color="primary",
                    className="mt-4 w-100"
                ),
            ], xs=12, md=2),
        ]),
        
        # Estatísticas Principais
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("MÉDIA MENSAL DE ENTRADAS", className="text-muted mb-2"),
                        html.H3(id="stat-media-entrada", children="R$ 5.000,00",
                               style={"color": CORES["entrada"]}),
                    ])
                ], className="mb-4")
            ], xs=12, sm=6, md=3),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("MÉDIA MENSAL DE SAÍDAS", className="text-muted mb-2"),
                        html.H3(id="stat-media-saida", children="R$ 2.500,00",
                               style={"color": CORES["saida"]}),
                    ])
                ], className="mb-4")
            ], xs=12, sm=6, md=3),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("ECONOMIA TOTAL", className="text-muted mb-2"),
                        html.H3(id="stat-economia-total", children="R$ 7.500,00",
                               style={"color": CORES["primaria"]}),
                    ])
                ], className="mb-4")
            ], xs=12, sm=6, md=3),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("TAXA DE ECONOMIA", className="text-muted mb-2"),
                        html.H3(id="stat-taxa-economia", children="50%",
                               style={"color": CORES["neutro"]}),
                    ])
                ], className="mb-4")
            ], xs=12, sm=6, md=3),
        ], className="mb-4"),
        
        # Gráfico de Categorias por Valor
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Top 10 Categorias por Gasto"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-top-categorias",
                                     style={"height": "400px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12),
        ]),
        
        # Gráficos em Grade
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Comparação Entrada vs Saída"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-comparacao-entrada-saida",
                                     style={"height": "350px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12, md=6),
            
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Distribuição de Gastos"),
                    dbc.CardBody([
                        dcc.Loading([
                            dcc.Graph(id="grafico-distribuicao-gastos",
                                     style={"height": "350px"})
                        ], type="default")
                    ])
                ], className="mb-4")
            ], xs=12, md=6),
        ], className="mb-4"),
        
        # Tabela de Categorias
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Análise por Categoria"),
                    dbc.CardBody([
                        dcc.Loading([
                            html.Div(id="tabela-categorias")
                        ], type="default")
                    ])
                ])
            ], xs=12)
        ]),
    ], fluid=True, className="p-4")

@callback(
    [
        Output("grafico-top-categorias", "figure"),
        Output("grafico-comparacao-entrada-saida", "figure"),
        Output("grafico-distribuicao-gastos", "figure"),
        Output("tabela-categorias", "children"),
    ],
    Input("btn-gerar-relatorio", "n_clicks"),
    State("dropdown-periodo-analytics", "value"),
    prevent_initial_call=False
)
def gerar_relatorio(n_clicks, periodo):
    """Gera os gráficos e tabelas de análise"""
    
    # Dados de exemplo
    categorias_gasto = {
        "Alimentação": 2500,
        "Transporte": 800,
        "Saúde": 600,
        "Entretenimento": 400,
        "Educação": 300,
        "Utilidades": 200,
        "Vestuário": 150,
        "Casa": 100,
        "Investimentos": 200,
        "Outros": 150,
    }
    
    # Gráfico de Top 10 Categorias
    categorias_sorted = dict(sorted(categorias_gasto.items(), 
                                    key=lambda x: x[1], reverse=True)[:10])
    
    fig_top = go.Figure(
        data=[go.Bar(
            x=list(categorias_sorted.values()),
            y=list(categorias_sorted.keys()),
            orientation='h',
            marker=dict(color=CORES["saida"]),
            text=[f"R$ {v:,.2f}" for v in categorias_sorted.values()],
            textposition='auto',
        )],
        layout=dict(
            height=400,
            margin=dict(l=150),
            plot_bgcolor="rgba(240, 245, 250, 0.5)",
            paper_bgcolor="white"
        )
    )
    
    # Gráfico de Comparação
    meses = ["Jun", "Mai", "Abr", "Mar", "Fev", "Jan"]
    entradas = [5000, 5000, 4500, 5000, 4800, 5000]
    saidas = [2500, 2300, 2100, 2200, 2400, 2500]
    
    fig_comparacao = go.Figure()
    fig_comparacao.add_trace(go.Bar(
        x=meses,
        y=entradas,
        name='Entradas',
        marker=dict(color=CORES["entrada"])
    ))
    fig_comparacao.add_trace(go.Bar(
        x=meses,
        y=saidas,
        name='Saídas',
        marker=dict(color=CORES["saida"])
    ))
    fig_comparacao.update_layout(
        barmode='group',
        height=350,
        plot_bgcolor="rgba(240, 245, 250, 0.5)",
        paper_bgcolor="white"
    )
    
    # Gráfico de Distribuição
    fig_dist = go.Figure(
        data=[go.Pie(
            labels=list(categorias_sorted.keys()),
            values=list(categorias_sorted.values()),
            marker=dict(colors=[
                CORES["saida"], CORES["primaria"], CORES["entrada"],
                CORES["neutro"], CORES["secundaria"], CORES["alerta"],
                "#f97316", "#06b6d4", "#8b5cf6", "#ec4899"
            ][:len(categorias_sorted)])
        )],
        layout=dict(height=350)
    )
    
    # Tabela de Categorias
    tabela = dbc.Table([
        html.Thead(
            html.Tr([
                html.Th("Categoria"),
                html.Th("Total", className="text-end"),
                html.Th("% do Total", className="text-end"),
                html.Th("Variação", className="text-end"),
            ])
        ),
        html.Tbody([
            html.Tr([
                html.Td(cat),
                html.Td(f"R$ {valor:,.2f}", className="text-end", 
                       style={"color": CORES["saida"]}),
                html.Td(f"{(valor/sum(categorias_gasto.values())*100):.1f}%", 
                       className="text-end"),
                html.Td(f"↑ 2.3%", className="text-end text-success"),
            ]) for cat, valor in sorted(categorias_gasto.items(), 
                                        key=lambda x: x[1], reverse=True)
        ])
    ], striped=True, bordered=True, hover=True, responsive=True, className="mt-3")
    
    return fig_top, fig_comparacao, fig_dist, tabela
