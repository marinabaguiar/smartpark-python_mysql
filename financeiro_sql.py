# financeiro_sql.py
# Responsável pelo cálculo, formatação de valores e consultas financeiras no banco.

from config import TARIFA_POR_HORA as VALOR_HORA, PERMANENCIA_MINIMA as COBRANCA_MINIMA_HORAS
from conexao import conectar


def calcular_cobranca(horas):
    """Recebe as horas (inteiro) e devolve o valor da cobrança (float)."""
    if horas < COBRANCA_MINIMA_HORAS:
        horas = COBRANCA_MINIMA_HORAS

    valor = horas * VALOR_HORA
    return float(valor)


def formatar_moeda(valor):
    """Devolve o valor no formato brasileiro, ex.: R$ 15,00."""
    if valor is None:
        valor = 0.0
    total_centavos = int(float(valor) * 100 + 0.5)
    reais = total_centavos // 100
    centavos = total_centavos % 100
    return f"R$ {reais},{centavos:02d}"


def obter_faturamento_total():
    """Consulta o valor total arrecadado (SUM) na tabela movimentacoes."""
    conn = conectar()
    if not conn:
        return 0.0
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COALESCE(SUM(valor), 0) FROM movimentacoes WHERE data_saida IS NOT NULL")
        resultado = cursor.fetchone()
        return float(resultado[0]) if resultado else 0.0
    finally:
        cursor.close()
        conn.close()
