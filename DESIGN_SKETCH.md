# 🎨 Esboço Visual - Controle Financeiro

## Página Principal (Dashboard)

```
┌─────────────────────────────────────────────────────────────────────┐
│ 💰 Controle Financeiro    Dashboard    Transações    Análises    👤 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Dashboard Financeiro                        ◄ Junho 2024    ► ✓    │
│  Bem-vindo ao seu controle financeiro pessoal                       │
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────┐│
│  │   ENTRADAS   │  │    SAÍDAS    │  │    SALDO     │  │ ECONOMIA ││
│  │ R$ 5.000,00  │  │ R$ 2.500,00  │  │ R$ 2.500,00  │  │   50%    ││
│  │ 📈 Entradas  │  │ 📉 Despesas  │  │ 💰 Diferença │  │ % de pouℌ││
│  └──────────────┘  └──────────────┘  └──────────────┘  └──────────┘│
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Distribuição de Despesas    │    Distribuição de Entradas          │
│  por Categoria               │    por Categoria                     │
│                              │                                      │
│   ╭─────────╮                │        ╱─────────╲                   │
│   ╱ Aliment ╲                │       │ Salário  │                   │
│  │ ─────────  │               │        ╲─────────╱                   │
│  │ Transporte │              │        1 categoria                  │
│   ╲ Outros  ╱               │                                      │
│    ╰─────────╯               │                                      │
│                              │                                      │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Evolução Mensal                                                    │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │                    ╱╲       ╱╲      ╱╲                        │ │
│  │ Entradas ─── ╱  ╲╱  ╲    ╱  ╲╱  ╲╱  ╲                       │ │
│  │            ╱        ╲  ╱                 ╲                    │ │
│  │ Saídas   ─────────────────────────────────  (com ondulações) │ │
│  │  Jan  Fev  Mar  Abr  Mai  Jun                                │ │
│  └───────────────────────────────────────────────────────────────┘ │
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│  Transações Recentes                                                │
│                                                                       │
│  Data      │ Descrição    │ Categoria    │ Valor        │ Status   │
│  ────────────────────────────────────────────────────────────────   │
│  23/06     │ Salário      │ Salário      │ +R$ 5.000   │ ✓ Entrada│
│  21/06     │ Mercado      │ Alimentação  │ -R$ 250     │ ✓ Saída  │
│  20/06     │ Uber         │ Transporte   │ -R$ 45      │ ✓ Saída  │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Página de Transações

```
┌─────────────────────────────────────────────────────────────────────┐
│ 💰 Controle Financeiro    Dashboard    Transações    Análises    👤 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Gerenciador de Transações                                          │
│  Adicione, edite e analise suas transações                          │
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──── Nova Transação ────────────────────────────────────────────┐ │
│  │                                                                │ │
│  │  Tipo de Transação:  ◉ 📥 Entrada    ○ 📤 Saída              │ │
│  │  Valor:              [  0.00  ]   R$                         │ │
│  │                                                                │ │
│  │  Descrição:          [__________________________]              │ │
│  │                                                                │ │
│  │  Categoria:          [▼ Selecione a categoria]               │ │
│  │  Data:               [ 23/06/2024 ]                          │ │
│  │                                                                │ │
│  │  Notas (opcional):   [Adicione notas...    ]                │ │
│  │                      [                     ]                │ │
│  │                                                                │ │
│  │  [     💾 Salvar Transação     ] [ 🔄 Limpar ]              │ │
│  │                                                                │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
│  ┌──── Filtros ──────────────────────────────────────────────────┐  │
│  │  Tipo: [▼ Todos]  Categoria: [▼ Todos]                      │  │
│  │  Data Início: [__/__/____]  Data Fim: [__/__/____]          │  │
│  │  [ 🔍 Aplicar ]  [ 🔄 Limpar ]                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                       │
│  ┌──── Histórico de Transações ──────────────────────────────────┐  │
│  │                                                                │  │
│  │ Data   │ Descr      │ Categoria    │ Valor      │ Ações      │  │
│  │ ──────────────────────────────────────────────────────────── │  │
│  │ 23/06  │ Salário    │ Salário      │ +5.000,00 │ ✏️ 🗑️   │  │
│  │ 21/06  │ Mercado    │ Alimentação  │ -250,00   │ ✏️ 🗑️   │  │
│  │ 20/06  │ Uber       │ Transporte   │ -45,00    │ ✏️ 🗑️   │  │
│  │                                                                │  │
│  └────────────────────────────────────────────────────────────────┘  │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Página de Análises

```
┌─────────────────────────────────────────────────────────────────────┐
│ 💰 Controle Financeiro    Dashboard    Transações    Análises    👤 │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Análises e Relatórios                                              │
│  Visualize suas finanças em detalhes                                │
│                                                                       │
│  Período: [▼ Últimos 30 dias]     [ 📊 Gerar Relatório ]           │
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌────┐│
│  │ MÉDIA MENSAL    │ │ MÉDIA MENSAL    │ │ ECONOMIA TOTAL  │ │TAXA││
│  │ DE ENTRADAS     │ │ DE SAÍDAS       │ │                 │ │    ││
│  │ R$ 5.000,00     │ │ R$ 2.500,00     │ │ R$ 7.500,00     │ │50% ││
│  └─────────────────┘ └─────────────────┘ └─────────────────┘ └────┘│
│                                                                       │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  Top 10 Categorias por Gasto                                        │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │ Alimentação      ██████████████████ 2.500  (50%)            │   │
│  │ Transporte       ████████ 800       (16%)                   │   │
│  │ Saúde            ████ 600           (12%)                   │   │
│  │ Entretenimento   ██ 400              (8%)                   │   │
│  │ Educação         ██ 300              (6%)                   │   │
│  │ Utilidades       ▌ 200               (4%)                   │   │
│  │ Vestuário        ▌ 150               (3%)                   │   │
│  │ Casa             ▌ 100               (2%)                   │   │
│  │ Investimentos    ▌ 200               (4%)                   │   │
│  │ Outros           ▌ 150               (3%)                   │   │
│  └──────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─ Comparação Entrada vs Saída ──┐  ┌─ Distribuição de Gastos ──┐ │
│  │                                │  │                            │ │
│  │  R$│         ▮ Entradas        │  │      ╱─────────╲          │ │
│  │    │         ▮ Saídas          │  │     ╱   Aliment ╲        │ │
│  │ 5k │     ▮   │      ▮   │      │  │    │             │       │ │
│  │    │     │   │▮     │   │▮  │ │  │    │ Transporte  │       │ │
│  │    │     │▮  │     │▮  │  │ │  │     ╲   Outros  ╱        │ │
│  │    │     │   │     │   │  │▮│  │       ╰─────────╯          │ │
│  │ 2k │     │   │     │   │  │   │  │                            │ │
│  │    └─────┴───┴─────┴───┴──┴───┘  │                            │ │
│  │      Jan Fev Mar Abr Mai Jun     │                            │ │
│  └────────────────────────────────┘  └────────────────────────────┘ │
│                                                                       │
│  ┌──── Análise por Categoria ────────────────────────────────────┐  │
│  │ Categoria    │ Total      │ % do Total │ Variação             │  │
│  │ ──────────────────────────────────────────────────────────── │  │
│  │ Alimentação  │ R$ 2.500   │ 50%        │ ↑ 2.3%              │  │
│  │ Transporte   │ R$ 800     │ 16%        │ ↑ 1.5%              │  │
│  │ Saúde        │ R$ 600     │ 12%        │ ↓ 3.2%              │  │
│  │ Outros       │ R$ 500     │ 22%        │ ↑ 5.1%              │  │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

## Design e Cores

### Paleta de Cores
```
Entrada (Ganho)        █ Verde (#10b981)
Saída (Despesa)        █ Vermelho (#ef4444)
Primária (Ação)        █ Azul (#3b82f6)
Neutro (Variação)      █ Roxo (#8b5cf6)
Secundária (Texto)     █ Cinza (#64748b)
Fundo                  █ Branco Sujo (#f8fafc)
```

### Características Visuais
- 📱 **Responsivo**: Funciona em mobile, tablet e desktop
- 🎨 **Moderno**: Design minimalista com cores clean
- ⚡ **Rápido**: Gráficos interativos com Plotly
- ♿ **Acessível**: Contraste adequado, textos descritivos
- 📊 **Dados Reais**: Conectado com Firebase em tempo real

## Comportamentos Interativos

### Dashboard
- ✅ Seletor de mês/ano com botões ← →
- ✅ Atualização automática a cada minuto
- ✅ Hover nos gráficos mostra detalhes
- ✅ Cards animados ao carregar

### Transações
- ✅ Validação em tempo real do formulário
- ✅ Filtros multiselect com busca
- ✅ Edição inline de transações
- ✅ Confirmação antes de deletar
- ✅ Feedback visual de sucesso/erro

### Análises
- ✅ Período selecionável (30d, 3m, 6m, 1y, custom)
- ✅ Gráficos comparativos lado-a-lado
- ✅ Tabelas com ordenação
- ✅ Download de relatórios (próximas versões)

## Estados e Feedback

```
✅ Sucesso        Verde com ícone de check
⚠️  Aviso          Amarelo com ícone de atenção
❌ Erro           Vermelho com ícone de erro
⏳ Carregando      Spinner animado
💾 Salvando       Feedback visual durante operação
```

## Tipografia

- **Títulos**: Inter Bold 2rem (H1), 1.75rem (H2)
- **Subtítulos**: Inter SemiBold 1.5rem (H3)
- **Corpo**: Inter Regular 0.95rem
- **Labels**: Inter Medium 0.85rem
- **Dados**: Inter SemiBold 1.25rem (para valores)

---

**Notas para Desenvolvimento:**
1. Todos os gráficos são interativos (zoom, pan, download)
2. Dados carregam via callbacks Dash (não precisa recarregar página)
3. Design mantém princípios de mobile-first
4. Cores têm bom contraste para acessibilidade
5. Ícones emoji para facilitar compreensão visual
