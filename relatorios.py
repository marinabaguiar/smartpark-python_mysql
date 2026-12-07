# relatorios.py
# Relatórios do SmartPark.
# Os relatórios leem dados do MySQL quando não recebem os números prontos.
# Se receberem os números (como na versão antiga em Python), usam esses números.

import config
from financeiro import calcular_cobranca, formatar_moeda
from conexao import conectar


def _contar(sql):
    # Roda uma consulta que devolve só um número inteiro, ex: COUNT(*)
    # Se não conseguir conectar no banco, devolve 0
    conn = conectar()
    if conn is None:
        return 0
    cursor = None
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        resultado = cursor.fetchone()
        if resultado is None or resultado[0] is None:
            return 0
        return int(resultado[0])
    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def _somar(sql):
    # Roda uma consulta que devolve só um valor com casas decimais, ex: SUM(valor)
    # Se não conseguir conectar no banco, devolve 0.0
    conn = conectar()
    if conn is None:
        return 0.0
    cursor = None
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        resultado = cursor.fetchone()
        if resultado is None or resultado[0] is None:
            return 0.0
        return float(resultado[0])
    finally:
        if cursor is not None:
            cursor.close()
        conn.close()


def mostrar_vagas(ocupadas=None):
    # Se ninguém passou o número de ocupadas, conta no banco
    if ocupadas is None:
        ocupadas = _contar(
            "SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NULL"
        )

    # max(0, ...) para nunca mostrar vaga negativa
    disponiveis = max(0, config.CAPACIDADE_MAXIMA - ocupadas)
    porcentagem = ocupadas / config.CAPACIDADE_MAXIMA * 100

    print("\n--------------- VAGAS DO ESTACIONAMENTO ---------------")
    print("Capacidade total:", config.CAPACIDADE_MAXIMA)
    print("Vagas ocupadas:", ocupadas)
    print("Vagas disponíveis:", disponiveis)
    print("Ocupação do estacionamento:", round(porcentagem, 1), "%")


def mostrar_faturamento(faturamento=None, saidas=None):
    # Se ninguém passou os números, busca no banco
    if faturamento is None:
        faturamento = _somar(
            "SELECT COALESCE(SUM(valor), 0) FROM movimentacoes "
            "WHERE data_saida IS NOT NULL"
        )
    if saidas is None:
        saidas = _contar(
            "SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NOT NULL"
        )

    print("\n--------------- RESUMO DO FATURAMENTO ---------------")
    print("Total recebido:", formatar_moeda(faturamento))
    print("Veículos que já saíram:", saidas)

    if saidas > 0:
        media = faturamento / saidas
        print("Valor médio por saída:", formatar_moeda(media))
    else:
        print("Valor médio por saída:", formatar_moeda(0))


def mostrar_relatorio(entradas=None, saidas=None, ocupadas=None, faturamento=None):
    # Se ninguém passou os números, busca no banco
    if entradas is None:
        entradas = _contar("SELECT COUNT(*) FROM movimentacoes")
    if saidas is None:
        saidas = _contar(
            "SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NOT NULL"
        )
    if ocupadas is None:
        ocupadas = _contar(
            "SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NULL"
        )
    if faturamento is None:
        faturamento = _somar(
            "SELECT COALESCE(SUM(valor), 0) FROM movimentacoes "
            "WHERE data_saida IS NOT NULL"
        )

    disponiveis = max(0, config.CAPACIDADE_MAXIMA - ocupadas)

    print("\n--------------- RELATÓRIO GERAL ---------------")
    print("Total de entradas:", entradas)
    print("Total de saídas:", saidas)
    print("Carros no estacionamento:", ocupadas)
    print("Vagas disponíveis:", disponiveis)
    print("Total recebido:", formatar_moeda(faturamento))
    print("-" * 47)


def mostrar_resumo_final():
    # Resumo mostrado ao encerrar o sistema (opção 0)
    entradas = _contar("SELECT COUNT(*) FROM movimentacoes")
    saidas = _contar(
        "SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NOT NULL"
    )
    faturamento = _somar(
        "SELECT COALESCE(SUM(valor), 0) FROM movimentacoes "
        "WHERE data_saida IS NOT NULL"
    )

    print("Total de entradas:", entradas)
    print("Total de saídas:", saidas)
    print("Faturamento:", formatar_moeda(faturamento))


def mostrar_tabela_precos():
    print("\n--------------- TABELA DE PREÇOS ---------------")
    print("Tarifa por hora:", formatar_moeda(config.TARIFA_POR_HORA))

    for horas in range(1, 6):
        valor = calcular_cobranca(horas)
        print(horas, "hora(s):", formatar_moeda(valor))