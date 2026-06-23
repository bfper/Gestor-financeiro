# 🚀 Guia de Deployment - Controle Financeiro

Este guia cobre como fazer deploy da aplicação em diferentes plataformas cloud.

## Sumário
1. [Google Cloud Run](#google-cloud-run) - ⭐ Recomendado
2. [Railway](#railway) - Fácil e rápido
3. [Render](#render) - Simplificado
4. [AWS Lambda](#aws-lambda) - Para quem quer serverless
5. [Configurações Pós-Deploy](#configurações-pós-deploy)

---

## Google Cloud Run ⭐

### Por que Google Cloud Run?
- ✅ Integrado com Firebase (mesmo projeto)
- ✅ Gratuito para 180k requisições/mês
- ✅ Auto-scaling automático
- ✅ Suporta Docker nativamente
- ✅ Sem gerenciamento de servidor

### Pré-requisitos
1. [Google Cloud SDK](https://cloud.google.com/sdk/docs/install) instalado
2. Projeto Google Cloud com Firebase ativado
3. Docker instalado (para teste local)

### Passo 1: Preparar Aplicação

Verifique se você tem:
- ✅ `Dockerfile` na raiz
- ✅ `.dockerignore` na raiz
- ✅ `requirements.txt` atualizado
- ✅ `.env` com todas as credenciais

### Passo 2: Fazer Login e Configurar

```bash
# Login no Google Cloud
gcloud auth login

# Defina o projeto
gcloud config set project seu-projeto-id

# Verifique a configuração
gcloud config list
```

### Passo 3: Build da Imagem Docker

```bash
# Build local para testar
docker build -t controle-financeiro:latest .

# Teste localmente
docker run -p 8080:8080 \
  -e FIREBASE_PROJECT_ID=seu-projeto-id \
  -e FIREBASE_PRIVATE_KEY_ID=sua-chave-id \
  controle-financeiro:latest
```

### Passo 4: Deploy no Cloud Run

```bash
# Submeter ao Container Registry do Google Cloud
gcloud builds submit \
  --tag gcr.io/seu-projeto-id/controle-financeiro:latest

# Deploy no Cloud Run
gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto-id/controle-financeiro:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --cpu 1 \
  --timeout 300 \
  --set-env-vars="FIREBASE_PROJECT_ID=seu-projeto-id,FIREBASE_PRIVATE_KEY_ID=sua-chave-id,FIREBASE_PRIVATE_KEY=sua-chave-privada,FIREBASE_CLIENT_EMAIL=seu-email@seu-projeto.iam.gserviceaccount.com,FIREBASE_CLIENT_ID=seu-cliente-id"
```

### Passo 5: Obter URL de Acesso

```bash
# Listar serviços
gcloud run services list --platform managed --region us-central1

# Você verá algo como:
# SERVICE    REGION       URL
# controle-financeiro  us-central1  https://controle-financeiro-xyz.run.app
```

### Passo 6: Configurar Domínio Personalizado (Opcional)

```bash
# Mapear domínio personalizado
gcloud run services update-traffic controle-financeiro \
  --to-revisions LATEST=100 \
  --region us-central1

# Configure DNS apontando para o Cloud Run
# Ex: seu-dominio.com → controle-financeiro-xyz.run.app
```

### Atualizações Futuras

```bash
# Fazer alterações localmente
# git commit suas mudanças

# Deploy automaticamente
gcloud builds submit --tag gcr.io/seu-projeto-id/controle-financeiro:latest

# Atualizar serviço (a URL permanece a mesma)
gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto-id/controle-financeiro:latest \
  --platform managed \
  --region us-central1 \
  --update-env-vars="DEBUG=False"
```

### Monitoramento

```bash
# Ver logs
gcloud run services describe controle-financeiro \
  --platform managed \
  --region us-central1

# Logs em tempo real
gcloud logging read "resource.service.name=controle-financeiro" \
  --limit 50 \
  --format json

# Ver métricas no Cloud Console
# https://console.cloud.google.com/run
```

---

## Railway

### Por que Railway?
- ✅ Interface simples e intuitiva
- ✅ Deploy automático via GitHub
- ✅ Ambiente gratuito funciona bem
- ✅ Suporta múltiplas linguagens
- ✅ Variáveis de ambiente gerenciadas via UI

### Passo 1: Preparar Repositório

```bash
# Inicializar Git (se não feito)
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/seu-usuario/controle-financeiro.git
git push -u origin main
```

### Passo 2: Criar Projeto no Railway

1. Acesse [railway.app](https://railway.app)
2. Clique em **"New Project"**
3. Selecione **"Deploy from GitHub"**
4. Conecte sua conta GitHub
5. Selecione o repositório `controle-financeiro`
6. Clique em **"Deploy"**

### Passo 3: Configurar Variáveis

1. No painel do Railway, vá para **"Settings"**
2. Clique em **"Variables"**
3. Adicione:
```env
FIREBASE_PROJECT_ID=seu-projeto-id
FIREBASE_PRIVATE_KEY_ID=sua-chave-id
FIREBASE_PRIVATE_KEY=sua-chave-privada
FIREBASE_CLIENT_EMAIL=seu-email@seu-projeto.iam.gserviceaccount.com
FIREBASE_CLIENT_ID=seu-cliente-id
DEBUG=False
```

### Passo 4: Configurar Build

1. Vá para **"Settings"** → **"Build & Deploy"**
2. Deixe as opções padrão
3. Railway detectará automaticamente o Dockerfile

### Passo 5: Deploy Automático

A partir de agora:
- Qualquer push para `main` dispara um novo deploy
- Railway reconstrói e redeplota automaticamente
- Sua URL é: `https://seu-app-name-prod.railway.app`

### Logs e Monitoramento

```
No dashboard do Railway:
1. Clique no projeto
2. Vá para "Logs"
3. Veja logs em tempo real
```

---

## Render

### Por que Render?
- ✅ Interface amigável
- ✅ Deploy de Web Services simplificado
- ✅ Gratuito com limitações (tempo de inatividade)
- ✅ Suporte a Docker
- ✅ PostgreSQL/MySQL integrados (se necessário)

### Passo 1: Preparar Repositório

Mesmo que Railway (ver acima)

### Passo 2: Criar no Render

1. Acesse [render.com](https://render.com)
2. Clique em **"New +"**
3. Selecione **"Web Service"**
4. Conecte seu repositório GitHub
5. Clique em **"Connect"**

### Passo 3: Configurar Serviço

```
Name:                controle-financeiro
Environment:         Python 3
Build Command:       pip install -r requirements.txt
Start Command:       gunicorn app:server
Instance Type:       Free (ou Starter)
```

### Passo 4: Adicionar Variáveis

1. Na aba **"Environment"**
2. Clique em **"Add Environment Variable"**
3. Adicione uma por uma:

```env
FIREBASE_PROJECT_ID
FIREBASE_PRIVATE_KEY_ID
FIREBASE_PRIVATE_KEY
FIREBASE_CLIENT_EMAIL
FIREBASE_CLIENT_ID
DEBUG=False
```

### Passo 5: Deploy

Clique em **"Create Web Service"** e aguarde (~5 min)

URL: `https://seu-app-name.onrender.com`

---

## AWS Lambda

Para um setup mais avançado com AWS.

### Pré-requisitos
- AWS CLI instalado
- Conta AWS com billing habilitado

### Passo 1: Criar Função Lambda

```bash
# Instalar SAM CLI
brew install aws-sam-cli

# Inicializar projeto
sam init

# Selecione:
# - Template: Dash Application
# - Runtime: Python 3.11
# - Docker: Yes (para local testing)
```

### Passo 2: Estrutura do SAM

```yaml
# template.yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Parameters:
  Environment:
    Type: String
    Default: dev

Globals:
  Function:
    Timeout: 300
    MemorySize: 1024
    Runtime: python3.11

Resources:
  DashFunction:
    Type: AWS::Serverless::Function
    Properties:
      FunctionName: controle-financeiro-dash
      Handler: app.app
      Runtime: python3.11
      Events:
        RootPath:
          Type: Api
          Properties:
            RestApiId: !Ref DashApi
            Path: /{proxy+}
            Method: ANY
        Root:
          Type: Api
          Properties:
            RestApiId: !Ref DashApi
            Path: /
            Method: ANY
      Environment:
        Variables:
          FIREBASE_PROJECT_ID: !Sub '{{resolve:secretsmanager:firebase:SecretString:project_id}}'
          FIREBASE_PRIVATE_KEY: !Sub '{{resolve:secretsmanager:firebase:SecretString:private_key}}'

  DashApi:
    Type: AWS::Serverless::Api
    Properties:
      StageName: !Ref Environment

Outputs:
  DashApi:
    Description: Dash API URL
    Value: !Sub 'https://${DashApi}.execute-api.${AWS::Region}.amazonaws.com/${Environment}'
```

### Passo 3: Build e Deploy

```bash
# Build
sam build

# Deploy
sam deploy --guided

# Ou redeploy após mudanças
sam deploy
```

---

## Configurações Pós-Deploy

### 1. Configurar CORS

Se o frontend estiver em domínio diferente:

```python
# Em app.py, adicione:
from flask_cors import CORS

CORS(app.server, resources={
    r"/api/*": {
        "origins": ["https://seu-dominio.com"],
        "methods": ["GET", "POST", "PUT", "DELETE"],
        "allow_headers": ["Content-Type"]
    }
})
```

### 2. Configurar HTTPS

```bash
# Cloud Run e Railway já incluem HTTPS

# Se usar domínio personalizado no Cloud Run:
# - Use Google Managed Certificate ou
# - Use Let's Encrypt com certbot
```

### 3. Configurar SSL/TLS

```
// Para domínios personalizados
Usar Google Cloud Armor ou Cloudflare
```

### 4. Monitorar Performance

```bash
# Cloud Run
# Vá para: https://console.cloud.google.com/run

# Railway
# Dashboard automático com métricas

# Render
# Vá para: https://dashboard.render.com
```

### 5. Configurar Alertas

**Cloud Run:**
```bash
gcloud monitoring policies create \
  --notification-channels=CHANNEL_ID \
  --display-name="Controle Financeiro - High Error Rate"
```

**Railway/Render:**
- Ambos têm notificações via email padrão

### 6. Backup de Dados

Firebase faz backup automático, mas você pode:

```bash
# Exportar dados do Firestore
gcloud firestore export gs://seu-bucket/backup-2024

# Importar dados
gcloud firestore import gs://seu-bucket/backup-2024
```

---

## Troubleshooting Deploy

### "Build falhou com erro Python"
```bash
# Verifique requirements.txt
pip freeze > requirements.txt

# Reconstrua e envie
git add requirements.txt
git commit -m "Update dependencies"
git push
```

### "Variaveis de ambiente não carregadas"
```bash
# Cloud Run
gcloud run services describe controle-financeiro \
  --platform managed \
  --region us-central1 \
  --format='value(spec.template.spec.containers[0].env)'

# Redefina se necessário
gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto-id/controle-financeiro \
  --update-env-vars="VARIAVEL=valor"
```

### "Timeout na primeira requisição"
- Aumente timeout em Cloud Run (até 3600s)
- Considere usar Google Cloud Tasks para jobs longos
- Otimize queries do Firebase

### "Aplicação muito lenta"
```bash
# Aumente recursos
gcloud run deploy controle-financeiro \
  --image gcr.io/seu-projeto-id/controle-financeiro \
  --memory 1Gi \
  --cpu 2
```

---

## Comparação de Plataformas

| Critério | Cloud Run | Railway | Render | Lambda |
|----------|-----------|---------|--------|--------|
| Facilidade | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Preço | 💰💰💰 | 💰💰💰💰 | 💰💰💰 | 💰💰 |
| Escalabilidade | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Integração Firebase | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Suporte | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

**Recomendação:** Cloud Run se você quer integração perfeita com Firebase, ou Railway/Render se quer simplicidade.

---

## Scripts de Automação

### Deploy Automático (GitHub Actions)

Crie `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Cloud Run

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Setup Cloud SDK
      uses: google-github-actions/setup-gcloud@v0
      with:
        service_account_key: ${{ secrets.GCP_SA_KEY }}
        project_id: ${{ secrets.GCP_PROJECT_ID }}
        export_default_credentials: true
    
    - name: Build and Push
      run: |
        gcloud builds submit --tag gcr.io/${{ secrets.GCP_PROJECT_ID }}/controle-financeiro
    
    - name: Deploy
      run: |
        gcloud run deploy controle-financeiro \
          --image gcr.io/${{ secrets.GCP_PROJECT_ID }}/controle-financeiro \
          --platform managed \
          --region us-central1 \
          --allow-unauthenticated
```

---

**Pronto para deploy! 🚀**
