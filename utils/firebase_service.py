"""
Serviço de integração com Firebase Firestore e Authentication
"""
import firebase_admin
from firebase_admin import credentials, firestore, auth as firebase_auth
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json
import os
from config import FIREBASE_CONFIG

class FirebaseService:
    """Gerencia todas as operações com Firebase"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(FirebaseService, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._initialized = True
        
        # Verificar se Firebase já foi inicializado
        try:
            self.db = firestore.client()
        except ValueError:
            # Firebase não inicializado, fazer isso agora
            try:
                # Tentar usar credenciais JSON
                if os.path.exists("firebase_config.json"):
                    cred = credentials.Certificate("firebase_config.json")
                else:
                    # Usar variáveis de ambiente
                    cred = credentials.Certificate(FIREBASE_CONFIG)
                
                firebase_admin.initialize_app(cred)
                self.db = firestore.client()
            except Exception as e:
                print(f"Erro ao inicializar Firebase: {e}")
                raise
    
    # ========== AUTENTICAÇÃO ==========
    
    def criar_usuario(self, email: str, senha: str, nome: str) -> Dict:
        """Cria um novo usuário no Firebase Auth e Firestore"""
        try:
            # Criar usuário no Authentication
            user = firebase_auth.create_user(
                email=email,
                password=senha,
                display_name=nome
            )
            
            # Criar documento do usuário no Firestore
            self.db.collection("usuarios").document(user.uid).set({
                "email": email,
                "nome": nome,
                "moeda": "BRL",
                "criado_em": datetime.now(),
                "atualizado_em": datetime.now(),
                "ativo": True,
                "avatar": "",
                "preferencias": {
                    "tema": "claro",
                    "notificacoes": True,
                    "idioma": "pt-BR"
                }
            })
            
            return {
                "sucesso": True,
                "uid": user.uid,
                "mensagem": "Usuário criado com sucesso"
            }
        except firebase_auth.EmailAlreadyExistsError:
            return {"sucesso": False, "mensagem": "Email já registrado"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def autenticar_usuario(self, email: str, senha: str) -> Dict:
        """Autentica um usuário (retorna token)"""
        try:
            from firebase_admin import auth
            # Nota: auth.sign_in_with_password requer REST API
            # Isso é tratado no frontend com Firebase SDK
            return {"sucesso": True, "mensagem": "Autenticação deve ser feita no frontend"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_usuario(self, uid: str) -> Dict:
        """Obtém dados do usuário"""
        try:
            doc = self.db.collection("usuarios").document(uid).get()
            if doc.exists:
                return {"sucesso": True, "dados": doc.to_dict()}
            return {"sucesso": False, "mensagem": "Usuário não encontrado"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def atualizar_usuario(self, uid: str, dados: Dict) -> Dict:
        """Atualiza dados do usuário"""
        try:
            dados["atualizado_em"] = datetime.now()
            self.db.collection("usuarios").document(uid).update(dados)
            return {"sucesso": True, "mensagem": "Usuário atualizado"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    # ========== TRANSAÇÕES ==========
    
    def adicionar_transacao(self, uid: str, transacao: Dict) -> Dict:
        """Adiciona uma nova transação"""
        try:
            transacao_doc = {
                **transacao,
                "uid": uid,
                "criado_em": datetime.now(),
                "atualizado_em": datetime.now(),
            }
            
            ref = self.db.collection("transacoes").add(transacao_doc)
            return {
                "sucesso": True,
                "id": ref[1].id,
                "mensagem": "Transação adicionada"
            }
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_transacoes(self, uid: str, filtros: Optional[Dict] = None) -> Dict:
        """Obtém transações do usuário com filtros opcionais"""
        try:
            query = self.db.collection("transacoes").where("uid", "==", uid)
            
            if filtros:
                if "categoria" in filtros:
                    query = query.where("categoria", "==", filtros["categoria"])
                if "tipo" in filtros:
                    query = query.where("tipo", "==", filtros["tipo"])
                if "data_inicio" in filtros:
                    query = query.where("data", ">=", filtros["data_inicio"])
                if "data_fim" in filtros:
                    query = query.where("data", "<=", filtros["data_fim"])
            
            query = query.order_by("data", direction=firestore.Query.DESCENDING)
            docs = query.stream()
            
            transacoes = []
            for doc in docs:
                transacao = doc.to_dict()
                transacao["id"] = doc.id
                transacoes.append(transacao)
            
            return {"sucesso": True, "dados": transacoes}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def atualizar_transacao(self, doc_id: str, dados: Dict) -> Dict:
        """Atualiza uma transação"""
        try:
            dados["atualizado_em"] = datetime.now()
            self.db.collection("transacoes").document(doc_id).update(dados)
            return {"sucesso": True, "mensagem": "Transação atualizada"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def deletar_transacao(self, doc_id: str) -> Dict:
        """Deleta uma transação"""
        try:
            self.db.collection("transacoes").document(doc_id).delete()
            return {"sucesso": True, "mensagem": "Transação deletada"}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_resumo_mes(self, uid: str, mes: int, ano: int) -> Dict:
        """Obtém resumo do mês (entrada, saída, saldo)"""
        try:
            primeiro_dia = datetime(ano, mes, 1)
            if mes == 12:
                ultimo_dia = datetime(ano + 1, 1, 1) - timedelta(days=1)
            else:
                ultimo_dia = datetime(ano, mes + 1, 1) - timedelta(days=1)
            
            query = self.db.collection("transacoes").where("uid", "==", uid)
            query = query.where("data", ">=", primeiro_dia)
            query = query.where("data", "<=", ultimo_dia)
            
            docs = query.stream()
            
            entrada = 0
            saida = 0
            
            for doc in docs:
                transacao = doc.to_dict()
                if transacao.get("tipo") == "entrada":
                    entrada += float(transacao.get("valor", 0))
                else:
                    saida += float(transacao.get("valor", 0))
            
            return {
                "sucesso": True,
                "entrada": entrada,
                "saida": saida,
                "saldo": entrada - saida
            }
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    # ========== ORÇAMENTOS ==========
    
    def criar_orcamento(self, uid: str, orcamento: Dict) -> Dict:
        """Cria um novo orçamento"""
        try:
            orcamento_doc = {
                **orcamento,
                "uid": uid,
                "criado_em": datetime.now(),
                "atualizado_em": datetime.now(),
            }
            
            ref = self.db.collection("orcamentos").add(orcamento_doc)
            return {
                "sucesso": True,
                "id": ref[1].id,
                "mensagem": "Orçamento criado"
            }
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_orcamentos(self, uid: str) -> Dict:
        """Obtém orçamentos do usuário"""
        try:
            docs = self.db.collection("orcamentos").where("uid", "==", uid).stream()
            
            orcamentos = []
            for doc in docs:
                orcamento = doc.to_dict()
                orcamento["id"] = doc.id
                orcamentos.append(orcamento)
            
            return {"sucesso": True, "dados": orcamentos}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    # ========== CONTAS BANCÁRIAS ==========
    
    def adicionar_conta(self, uid: str, conta: Dict) -> Dict:
        """Adiciona uma conta bancária"""
        try:
            conta_doc = {
                **conta,
                "uid": uid,
                "criado_em": datetime.now(),
                "atualizado_em": datetime.now(),
            }
            
            ref = self.db.collection("contas").add(conta_doc)
            return {
                "sucesso": True,
                "id": ref[1].id,
                "mensagem": "Conta adicionada"
            }
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
    
    def obter_contas(self, uid: str) -> Dict:
        """Obtém contas do usuário"""
        try:
            docs = self.db.collection("contas").where("uid", "==", uid).stream()
            
            contas = []
            for doc in docs:
                conta = doc.to_dict()
                conta["id"] = doc.id
                contas.append(conta)
            
            return {"sucesso": True, "dados": contas}
        except Exception as e:
            return {"sucesso": False, "mensagem": f"Erro: {str(e)}"}
