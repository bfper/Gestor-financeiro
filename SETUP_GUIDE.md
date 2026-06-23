# 🔧 Guia Completo de Configuração - Controle Financeiro

Este guia passo-a-passo explica como configurar o projeto localmente e em cloud.

## Sumário
1. [Pré-requisitos](#pré-requisitos)
2. [Configuração do Firebase](#configuração-do-firebase)
3. [Configuração Local](#configuração-local)
4. [Teste da Aplicação](#teste-da-aplicação)
5. [Deployment em Cloud](#deployment-em-cloud)
6. [Troubleshooting](#troubleshooting)

---

## Pré-requisitos

### Instalar Python
- **Windows**: Download em [python.org](https://www.python.org/downloads/)
- **Mac**: `brew install python3`
- **Linux**: `sudo apt-get install python3 python3-pip`

Verificar versão (deve ser 3.9+):
```bash
python --version
```

### Instalar Git
- Download em [git-scm.com](https://git-scm.com/download)

### Criar Contas Necessárias
- [ ] Google Account (para Firebase)
- [ ] GitHub Account (para versionar código)
- [ ] Plaid Account (opcional, para integração bancária)

---

## Configuração do Firebase

### Passo 1: Criar Projeto no Firebase

1. Acesse [Firebase Console](https://console.firebase.google.com/)
2. Clique em **"Criar projeto"**
3. Nome do projeto: `Controle Financeiro` (ou similar)
4. Desmarque "Ativar Google Analytics" (opcional)
5. Clique em **"Criar projeto"**
6. Aguarde a criação (~1 minuto)

### Passo 2: Ativar Firestore Database

1. No menu lateral, clique em **"Firestore Database"**
2. Clique em **"Criar banco de dados"**
3. Selecione modo: **"Modo de teste"** (para desenvolvimento)
   > ⚠️ Em produção, use regras de segurança
4. Localização: **"us-central1"** (mais próximo do Brasil)
5. Clique em **"Criar"**

### Passo 3: Ativar Firebase Authentication

1. No menu lateral, clique em **"Authentication"**
2. Clique em **"Começar"**
3. Clique em **"E-mail/Senha"**
4. Ative "E-mail/Senha"
5. Salve as alterações
6. (Opcional) Ative "Google Sign-in"

### Passo 4: Gerar Chave de Serviço

1. Clique no ícone de **engrenagem** (⚙️) no topo
2. Selecione **"Configurações do projeto"**
3. Vá para a aba **"Contas de serviço"**
4. Clique em **"Gerar nova chave privada"**
5. Clique em **"Gerar chave"**
6. Um arquivo JSON será baixado (ex: `controle-financeiro-xxxxx.json`)
7. **Salve em local seguro** - você precisará dela!

### Passo 5: Configurar Firestore Security Rules

1. Volte para **"Firestore Database"**
2. Vá para a aba **"Regras"**
3. Substitua as regras padrão por:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Usuários podem acessar apenas seus próprios dados
    match /usuarios/{uid} {
      allow read, write: if request.auth.uid == uid;
    }
    
    // Transações: apenas o proprietário pode acessar
    match /transacoes/{transacao} {
      allow read, write: if request.auth.uid == resource.data.uid;
      allow create: if request.auth.uid == request.resource.data.uid;
    }
    
    // Orçamentos: apenas o proprietário pode acessar
    match /orcamentos/{orcamento} {
      allow read, write: if request.auth.uid == resource.data.uid;
      allow create: if request.auth.uid == request.resource.data.uid;
    }
    
    // Contas: apenas o proprietário pode acessar
    match /contas/{conta} {
      allow read, write: if request.auth.uid == resource.data.uid;
      allow create: if request.auth.uid == request.resource.data.uid;
    }
  }
}
```

4. Clique em **"Publicar"**

---

## Configuração Local

### Passo 1: Clonar Repositório

```bash
git clone https://github.com/bfper/Controle-financeiro.git
cd controle-financeiro
```

### Passo 2: Criar Ambiente Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

Você saberá que está ativo quando aparecer `(venv)` no prompt.

### Passo 3: Instalar Dependências

```bash
pip install -r requirements.txt
```

### Passo 4: Configurar Variáveis de Ambiente

1. Copie o arquivo de exemplo:
```bash
cp .env.example .env
```

2. Abra o arquivo `.env` em um editor de texto

3. Preencha com suas credenciais do Firebase:
```env
FIREBASE_TYPE=service_account
FIREBASE_PROJECT_ID=seu-projeto-id
FIREBASE_PRIVATE_KEY_ID=sua-chave-id
FIREBASE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\nSua-chave-aqui\n-----END PRIVATE KEY-----"
FIREBASE_CLIENT_EMAIL=seu-email@seu-projeto.iam.gserviceaccount.com
FIREBASE_CLIENT_ID=seu-cliente-id
DEBUG=True
```

4. Encontre esses valores no arquivo JSON que baixou:
   - Abra o arquivo JSON (ex: `controle-financeiro-xxxxx.json`)
   - Copie os valores:
     - `project_id` → `FIREBASE_PROJECT_ID`
     - `private_key_id` → `FIREBASE_PRIVATE_KEY_ID`
     - `private_key` → `FIREBASE_PRIVATE_KEY`
     - `client_email` → `FIREBASE_CLIENT_EMAIL`
     - `client_id` → `FIREBASE_CLIENT_ID`

### Passo 5: Adicionar Chave JSON (Alternativa)

Se preferir usar arquivo JSON:
1. Coloque o arquivo JSON na raiz do projeto
2. Renomeie para `firebase_config.json`
3. Adicione ao `.gitignore` (não versionar!)

---

## Teste da Aplicação

### Verificar Configuração

```bash
python -c "from config import FIREBASE_CONFIG; print('Configuração OK' if FIREBASE_CONFIG['project_id'] else 'Erro')"
```

### Executar Aplicação

```bash
python app.py
```

Você deve ver:
```
Dash is running on http://127.0.0.1:8050/

WARNING: This is a development server. Do not use it in production.
```

### Acessar no Navegador

1. Abra: http://localhost:8050
2. Você deve ver o Dashboard do Controle Financeiro
3. Teste criando uma transação

### Testar Conexão com Firebase

1. Vá para "Transações"
2. Crie uma transação de teste
3. Verifique se aparece no Firebase Firestore:
   - Abra [Firebase Console](https://console.firebase.google.com/)
   - Clique em "Firestore Database"
   - Você deve ver a coleção "transacoes" com o registro

---

## Deployment em Cloud

### Opção 1: Google Cloud Run (Recomendado)

#### Pré-requisitos
- [Google Cloud SDK](https://cloud.google.com/sdk/docs/install) instalado
- Projeto Google Cloud criado (mesmo do Firebase)

#### Passos

1. **Fazer login no Google Cloud:**
```bash
gcloud auth login
gcloud config set project seu-projeto-id
```

2. **Criar arquivo `Dockerfile`:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

COPY . .

ENV FLASK_ENV=production

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--timeout", "300", "app:server"]
```

3. **Criar arquivo `.dockerignore`:**
```
__pycache__
.env
.git
.gitignore
venv/
```

4. **Deploy:**
```bash
gcloud builds submit --tag gcr.io/seu-projeto-id/controle-financeiro

gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto-id/controle-financeiro \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars="FIREBASE_PROJECT_ID=seu-projeto-id,FIREBASE_PRIVATE_KEY_ID=sua-chave-id,..." \
  --memory 512Mi
```

5. **Obter URL de acesso:**
```bash
gcloud run services list --platform managed
```

### Opção 2: Heroku (Descontinuado)

Nota: Heroku descontinuou plano gratuito. Considere Google Cloud Run.

### Opção 3: Railway

1. Acesse [Railway.app](https://railway.app)
2. Conecte seu repositório GitHub
3. Configure variáveis de ambiente
4. Deploy automático a cada push

### Opção 4: Render

1. Acesse [Render.com](https://render.com)
2. Crie novo Web Service
3. Conecte repositório GitHub
4. Configure como Python/Gunicorn
5. Adicione variáveis de ambiente
6. Deploy automático

---

## Troubleshooting

### Erro: "ModuleNotFoundError: No module named 'dash'"

**Solução:**
```bash
# Verifique se o ambiente virtual está ativo
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# Instale novamente
pip install -r requirements.txt
```

### Erro: "FIREBASE_PROJECT_ID" não encontrada

**Solução:**
1. Verifique se arquivo `.env` existe na raiz do projeto
2. Verifique se as variáveis estão preenchidas
3. Reinicie a aplicação

### Erro: "Erro ao conectar Firebase"

**Solução:**
1. Verifique se Firestore está ativado
2. Verifique se as credenciais estão corretas
3. Verifique a URL do projeto Firebase
4. Tente novamente

### Aplicação muito lenta

**Soluções:**
- Aumente recursos na Cloud Run (512Mi → 1Gi)
- Adicione índices no Firestore
- Ative cache de gráficos
- Considere usar CDN

### Erro: "Port 8050 already in use"

**Solução:**
```bash
# Mude a porta
PORT=8051 python app.py

# Ou mate o processo (Mac/Linux)
lsof -ti:8050 | xargs kill -9
```

### Permissões negadas ao escrever no Firestore

**Solução:**
1. Verifique as Firestore Security Rules
2. Confirme que `uid` está correto
3. Tente modo "test" para desenvolvimento:
   - Firestore → Regras → Modo de teste

### Dados não aparecem após login

**Solução:**
1. Verifique se usuário está autenticado corretamente
2. Confirme `uid` no store do Dash
3. Verifique regras de segurança do Firestore
4. Tente limpar localStorage do navegador

---

## Próximos Passos

- ✅ Configuração completa
- 📱 Teste em diferentes dispositivos
- 🔐 Implemente 2FA (autenticação de dois fatores)
- 📊 Importe dados históricos (se houver)
- 🎨 Customize cores e temas
- 🔗 Configure domínio personalizado

## Documentação Adicional

- [Dash Documentation](https://dash.plotly.com/)
- [Firebase Documentation](https://firebase.google.com/docs)
- [Plotly Documentation](https://plotly.com/python/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)

## Suporte

- 📖 Leia [README.md](README.md)
- 🐛 Abra uma [Issue](https://github.com/bfper/Controle-financeiro/issues)
- 💬 Veja [Discussions](https://github.com/bfper/Controle-financeiro/discussions)

---

**Pronto! Sua aplicação de Controle Financeiro está configurada e pronta para usar! 🎉**
