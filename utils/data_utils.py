"""
Utilitários para manipulação de dados e formatação
"""
import pandas as pd
from datetime import datetime
from typing import List, Dict
from config import SIMBOLO_MOEDA, CASAS_DECIMAIS

def formatar_moeda(valor: float) -> str:
    """Formata valor para moeda brasileira"""
    return f"{SIMBOLO_MOEDA} {valor:,.{CASAS_DECIMAIS}f}".replace(",", "_").replace(".", ",").replace("_", ".")

def formatar_data(data: datetime) -> str:
    """Formata data para formato brasileiro"""
    return data.strftime("%d/%m/%Y")

def formatar_data_hora(data: datetime) -> str:
    """Formata data e hora para formato brasileiro"""
    return data.strftime("%d/%m/%Y %H:%M")

def parseador_data(data_str: str) -> datetime:
    """Converte string em data (formato brasileiro)"""
    try:
        return datetime.strptime(data_str, "%d/%m/%Y")
    except:
        return datetime.now()

def obter_mes_ano_anterior(mes: int, ano: int):
    """Retorna mês e ano anterior"""
    if mes == 1:
        return 12, ano - 1
    return mes - 1, ano

def obter_mes_ano_proximo(mes: int, ano: int):
    """Retorna mês e ano próximo"""
    if mes == 12:
        return 1, ano + 1
    return mes + 1, ano

def obter_nome_mes(mes: int) -> str:
    """Retorna nome do mês em português"""
    meses = [
        "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]
    return meses[mes - 1]

def calcular_percentual(valor: float, total: float) -> float:
    """Calcula percentual"""
    if total == 0:
        return 0
    return (valor / total) * 100

def transacoes_para_dataframe(transacoes: List[Dict]) -> pd.DataFrame:
    """Converte lista de transações para DataFrame"""
    if not transacoes:
        return pd.DataFrame()
    
    df = pd.DataFrame(transacoes)
    
    # Converter datas
    if 'data' in df.columns:
        df['data'] = pd.to_datetime(df['data'])
    
    return df

def agrupar_por_categoria(transacoes: List[Dict], tipo: str = None) -> Dict:
    """Agrupa transações por categoria"""
    agrupadas = {}
    
    for transacao in transacoes:
        if tipo and transacao.get('tipo') != tipo:
            continue
        
        categoria = transacao.get('categoria', 'Sem categoria')
        valor = float(transacao.get('valor', 0))
        
        if categoria not in agrupadas:
            agrupadas[categoria] = 0
        
        agrupadas[categoria] += valor
    
    return agrupadas

def agrupar_por_mes(transacoes: List[Dict], tipo: str = None) -> Dict:
    """Agrupa transações por mês"""
    agrupadas = {}
    
    for transacao in transacoes:
        if tipo and transacao.get('tipo') != tipo:
            continue
        
        data = transacao.get('data')
        if isinstance(data, str):
            data = datetime.fromisoformat(data.replace('Z', '+00:00'))
        
        mes_ano = data.strftime("%m/%Y") if hasattr(data, 'strftime') else "Inválido"
        valor = float(transacao.get('valor', 0))
        
        if mes_ano not in agrupadas:
            agrupadas[mes_ano] = 0
        
        agrupadas[mes_ano] += valor
    
    return agrupadas

def calcular_saldo_acumulado(transacoes: List[Dict]) -> float:
    """Calcula saldo acumulado de transações"""
    saldo = 0
    
    for transacao in transacoes:
        valor = float(transacao.get('valor', 0))
        
        if transacao.get('tipo') == 'entrada':
            saldo += valor
        else:
            saldo -= valor
    
    return saldo

def validar_transacao(transacao: Dict) -> tuple[bool, str]:
    """Valida dados de uma transação"""
    
    if not transacao.get('descricao'):
        return False, "Descrição é obrigatória"
    
    if not transacao.get('valor'):
        return False, "Valor é obrigatório"
    
    try:
        valor = float(transacao.get('valor', 0))
        if valor <= 0:
            return False, "Valor deve ser maior que zero"
    except:
        return False, "Valor inválido"
    
    if transacao.get('tipo') not in ['entrada', 'saida']:
        return False, "Tipo deve ser 'entrada' ou 'saida'"
    
    if not transacao.get('categoria'):
        return False, "Categoria é obrigatória"
    
    if not transacao.get('data'):
        return False, "Data é obrigatória"
    
    return True, "Transação válida"
