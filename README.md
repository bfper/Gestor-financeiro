# 💰 Controle Financeiro - Sistema Inteligente

Sistema moderno e intuitivo para controle financeiro pessoal/familiar desenvolvido com Python, Dash e Firebase.

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Dash](https://img.shields.io/badge/Dash-2.14+-blue?logo=plotly&logoColor=white)](https://dash.plotly.com/)
[![Firebase](https://img.shields.io/badge/Firebase-Latest-orange?logo=firebase&logoColor=white)](https://firebase.google.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## ✨ Características

### 📊 Dashboard Interativo
- **Resumo Financeiro**: Visualize entradas, saídas e saldo em tempo real
- **Gráficos Dinâmicos**: Análise visual de despesas por categoria
- **Tendências**: Acompanhe a evolução mensal do seu orçamento
- **Transações Recentes**: Histórico rápido das últimas operações

### 💳 Gerenciador de Transações
- **Adicionar Transações**: Interface simples para registrar entradas/saídas
- **Categorizar**: Use categorias predefinidas ou crie as suas
- **Filtros Avançados**: Busque por período, categoria ou valor
- **Edição**: Corrija transações registradas por engano
- **Exclusão Segura**: Remova transações com confirmação

### 📈 Análises e Relatórios
- **Top Categorias**: Identifique onde você gasta mais
- **Comparações**: Entradas vs Saídas mês a mês
- **Taxa de Economia**: Calcule seu percentual de poupança
- **Variações**: Acompanhe mudanças em seus padrões de gastos

### 👥 Múltiplos Usuários
- **Contas Separadas**: Cada membro da família tem sua própria conta
- **Sincronização**: Dados sincronizados em tempo real via Firebase
- **Segurança**: Autenticação segura com Firebase Auth

### 🏦 Integração Bancária (Plaid)
- **Importação Automática**: Conecte suas contas bancárias
- **Sincronização**: Transações automaticamente categorizedas
- **Suporte**: Integração com principais bancos brasileiros

## 🚀 Início Rápido

### Pré-requisitos
- Python 3.9+
- Conta no Firebase (gratuita)
- Conta no Plaid (opcional, para integração bancária)
- Git

### Instalação Local

1. **Clone o repositório**
```bash
git clone https://github.com/bfper/Controle-financeiro.git
cd controle-financeiro
```

2. **Crie um ambiente virtual**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure o Firebase** (veja SETUP_GUIDE.md)
```bash
cp .env.example .env
# Edite .env com suas credenciais do Firebase
```

5. **Execute a aplicação**
```bash
python app.py
```

A aplicação estará disponível em: `http://localhost:8050`

## 📋 Estrutura do Projeto

```
controle-financeiro/
├── app.py                          # Aplicação principal
├── config.py                       # Configurações
├── requirements.txt                # Dependências
├── .env.example                    # Exemplo de variáveis
├── firebase_config.json            # Credenciais (não versionar!)
│
├── utils/                          # Utilitários
│   ├── firebase_service.py         # Integração com Firebase
│   ├── data_utils.py               # Funções de manipulação de dados
│   └── __init__.py
│
├── pages/                          # Páginas da aplicação
│   ├── dashboard.py                # Dashboard principal
│   ├── transactions.py             # Gerenciador de transações
│   ├── analytics.py                # Análises e relatórios
│   └── __init__.py
│
├── assets/                         # Recursos estáticos
│   └── custom.css                  # Estilos personalizados
│
└── docs/
    ├── SETUP_GUIDE.md              # Guia de configuração
    ├── DEPLOYMENT.md               # Guia de deployment
    └── API.md                      # Documentação da API
```

## 🔧 Configuração

### Firebase
1. Crie um projeto no [Firebase Console](https://console.firebase.google.com)
2. Ative Firestore Database
3. Ative Firebase Authentication
4. Crie uma chave de serviço (Service Account)
5. Configure as variáveis de ambiente

Veja [SETUP_GUIDE.md](SETUP_GUIDE.md) para instruções detalhadas.

### Variáveis de Ambiente
```env
FIREBASE_PROJECT_ID=seu-projeto-id
FIREBASE_PRIVATE_KEY_ID=sua-chave-id
FIREBASE_PRIVATE_KEY=sua-chave-privada
FIREBASE_CLIENT_EMAIL=seu-email@seu-projeto.iam.gserviceaccount.com
FIREBASE_CLIENT_ID=seu-cliente-id

# Opcional
PLAID_CLIENT_ID=seu-client-id
PLAID_SECRET=seu-secret
```

## 📱 Uso

### Criar Primeira Transação
1. Acesse a aba "Transações"
2. Selecione o tipo (Entrada/Saída)
3. Preencha os dados
4. Clique em "Salvar Transação"

### Visualizar Gráficos
- Dashboard mostra resumo automático
- Análises detalham tendências por período
- Selecione o período desejado

### Filtrar Transações
1. Use os filtros na página de Transações
2. Combine filtros (tipo, categoria, data)
3. Clique em "Aplicar Filtros"

## 🌐 Deploy

### Cloud Run (Google Cloud)
```bash
# Build da imagem Docker
gcloud builds submit --tag gcr.io/seu-projeto/controle-financeiro

# Deploy
gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto/controle-financeiro \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Heroku
```bash
# Faça login no Heroku
heroku login

# Crie um app
heroku create seu-app-controle-financeiro

# Configure variáveis
heroku config:set FIREBASE_PROJECT_ID=seu-projeto-id

# Deploy
git push heroku main
```

Veja [DEPLOYMENT.md](docs/DEPLOYMENT.md) para mais opções.

## 🔐 Segurança

- ✅ Credenciais armazenadas em variáveis de ambiente
- ✅ Autenticação Firebase integrada
- ✅ Validação de entrada em todas as formas
- ✅ HTTPS em produção
- ✅ Dados criptografados no Firebase

**Importante**: Nunca comite arquivos com credenciais (`.env`, `firebase_config.json`)

## 📊 Dashboard Preview

O dashboard inclui:
- **Cards de Resumo**: Entrada, Saída, Saldo, Taxa de Economia
- **Gráficos de Pizza**: Distribuição por categoria
- **Gráficos de Linha**: Evolução mensal
- **Tabelas**: Transações recentes com filtros
- **Responsivo**: Funciona em desktop, tablet e mobile

## 🛠️ Desenvolvimento

### Instalar em modo desenvolvimento
```bash
pip install -r requirements.txt
# Dev mode ativa hot-reload
python app.py --debug
```

### Estrutura de Callbacks Dash
Os callbacks estão organizados por página:
- `pages/dashboard.py` - Callbacks do dashboard
- `pages/transactions.py` - Callbacks de transações
- `pages/analytics.py` - Callbacks de análises

### Adicionar Nova Página
1. Crie `pages/nova_pagina.py`
2. Implemente `criar_layout_nova_pagina(uid)`
3. Adicione callback de rota em `app.py`
4. Adicione link na navbar

## 📚 Documentação

- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Guia completo de configuração
- [DEPLOYMENT.md](docs/DEPLOYMENT.md) - Como fazer deploy em cloud
- [API.md](docs/API.md) - Documentação das APIs locais

## 🐛 Problemas Comuns

### Erro: "Firebase não inicializado"
- Verifique se `.env` está preenchido corretamente
- Confirme que as credenciais do Firebase são válidas

### Erro: "Porta 8050 em uso"
- Altere a porta em `app.py` ou use `PORT=8051 python app.py`

### Gráficos não aparecem
- Verifique o console do navegador (F12)
- Confirme que os dados estão sendo retornados

## 🤝 Contribuindo

Sugestões e melhorias são bem-vindas!

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Bernardo Franco Perazz**
- GitHub: [@bfper](https://github.com/bfper)
- Email: seu-email@example.com

## 📞 Suporte

- 📧 Email: contato@example.com
- 💬 Issues: [GitHub Issues](https://github.com/bfper/Controle-financeiro/issues)
- 📖 Documentação: [Wiki](https://github.com/bfper/Controle-financeiro/wiki)

## 🙏 Agradecimentos

- [Plotly Dash](https://dash.plotly.com/) - Framework web
- [Firebase](https://firebase.google.com/) - Backend
- [Bootstrap](https://getbootstrap.com/) - UI Framework
- [Plaid](https://plaid.com/) - Integração bancária

## 🎯 Roadmap

- [ ] Orçamentos personalizados
- [ ] Notificações de limite de gasto
- [ ] Export em PDF/CSV
- [ ] App mobile com React Native
- [ ] Previsões com IA
- [ ] Integração com mais bancos
- [ ] Modo offline com sincronização
- [ ] Compartilhamento de categoria entre usuários

---

**Desenvolvido com ❤️ para controlar suas finanças com facilidade**
