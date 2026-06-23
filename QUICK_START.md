# ⚡ Quick Start - 5 Minutos para Começar

Guia rápido para colocar a aplicação rodando localmente em poucos minutos.

## 1️⃣ Clone o Repositório

```bash
git clone https://github.com/bfper/Controle-financeiro.git
cd controle-financeiro
```

## 2️⃣ Crie Ambiente Virtual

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

## 3️⃣ Instale Dependências

```bash
pip install -r requirements.txt
```

## 4️⃣ Configure Firebase

### Rápido (Teste Local)

```bash
# Copie o arquivo de exemplo
cp .env.example .env

# Edite .env com suas credenciais do Firebase
# (veja passo 5 para obter as credenciais)
```

### Obter Credenciais Firebase

1. Vá para [Firebase Console](https://console.firebase.google.com/)
2. Crie um novo projeto (nome: "Controle Financeiro")
3. Clique em ⚙️ → "Configurações do Projeto"
4. Vá para "Contas de Serviço"
5. Clique "Gerar Nova Chave Privada"
6. Um arquivo JSON será baixado
7. Abra esse arquivo e copie os valores:

```env
FIREBASE_PROJECT_ID=xxx
FIREBASE_PRIVATE_KEY_ID=xxx
FIREBASE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\nxxx\n-----END PRIVATE KEY-----"
FIREBASE_CLIENT_EMAIL=xxx
FIREBASE_CLIENT_ID=xxx
```

## 5️⃣ Prepare o Firebase

### Ativar Firestore

1. Firebase Console → "Firestore Database"
2. Clique "Criar banco de dados"
3. Modo: "Teste"
4. Localização: "us-central1"
5. Pronto!

### Ativar Authentication

1. Firebase Console → "Authentication"
2. Clique "Começar"
3. Ative "Email/Senha"
4. Pronto!

## 6️⃣ Execute a Aplicação

```bash
python app.py
```

Você verá:
```
Dash is running on http://127.0.0.1:8050/
```

## 7️⃣ Abra no Navegador

Acesse: **http://localhost:8050**

✅ Pronto! A aplicação está rodando localmente.

---

## 📝 O Que Fazer Agora?

### Teste Local
- [ ] Acesse http://localhost:8050
- [ ] Teste criar uma transação
- [ ] Veja aparecer no Dashboard
- [ ] Verifique no Firebase Console

### Próximo: Deploy
- Leia [DEPLOYMENT.md](DEPLOYMENT.md)
- Escolha Google Cloud Run (recomendado)
- Deploy automático em ~10 minutos

### Customizar
- Edite cores em `config.py`
- Adicione categorias em `config.py`
- Customize layout em `pages/`

---

## 🆘 Problemas Comuns

### "ModuleNotFoundError: No module named 'dash'"
```bash
# Ambiente virtual não está ativo
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Instale novamente
pip install -r requirements.txt
```

### "Porta 8050 em uso"
```bash
PORT=8051 python app.py
```

### Firebase não inicializa
```
❌ Erro: Credenciais não carregadas

✅ Solução:
1. Verifique se .env existe na raiz
2. Confira se FIREBASE_PROJECT_ID está preenchido
3. Reinicie a aplicação
```

---

## 📚 Próximos Passos

1. **Setup Completo**: [SETUP_GUIDE.md](SETUP_GUIDE.md)
2. **Deploy em Cloud**: [DEPLOYMENT.md](DEPLOYMENT.md)
3. **Visual das Páginas**: [DESIGN_SKETCH.md](DESIGN_SKETCH.md)
4. **Documentação**: [README.md](README.md)

---

## 💡 Dicas

### Desenvolvimento Rápido
- Dash recarrega automaticamente (hot-reload)
- Use `DEBUG=True` em `.env`
- Abra console (F12) para erros

### Firebase
- Acesse dados em tempo real
- Firebase Console → Firestore Database
- Veja suas transações aparecerem

### Gráficos
- Hover para ver valores
- Clique para zoom
- Ícone de câmera para download

---

## 📱 Testar em Mobile

```bash
# Obter seu IP local
ipconfig getifaddr en0  # Mac
hostname -I            # Linux
ipconfig                # Windows (veja IPv4 Address)

# Acesse pelo mobile na rede local
# http://SEU_IP_LOCAL:8050
```

---

## ✅ Checklist

- [ ] Clonou repositório
- [ ] Criou ambiente virtual
- [ ] Instalou dependências
- [ ] Configurou Firebase
- [ ] Aplicação rodando em localhost:8050
- [ ] Teste criar transação
- [ ] Dashboard atualiza em tempo real
- [ ] Pronto para deploy!

---

**Parabéns! Sua aplicação está rodando! 🎉**

Próximo passo: [DEPLOYMENT.md](DEPLOYMENT.md) para colocar em produção.
