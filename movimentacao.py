# movimentacao_sql.py
# Entrada, saída e cancelamento de veículos integrados ao MySQL.

import math
from datetime import datetime
from config import CAPACIDADE_MAXIMA as TOTAL_VAGAS, HORA_ABERTURA, HORA_FECHAMENTO
from conexao import conectar
import financeiro as fin


def dentro_do_horario():
    """Verifica se a hora atual do sistema está dentro do horário de funcionamento."""
    hora_atual = datetime.now().hour
    return HORA_ABERTURA <= hora_atual < HORA_FECHAMENTO


def contar_vagas_ocupadas():
    """Consulta no banco quantos veículos estão estacionados no momento (sem data_saida)."""
    conn = conectar()
    if not conn:
        return 0
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM movimentacoes WHERE data_saida IS NULL")
        resultado = cursor.fetchone()
        return resultado[0] if resultado else 0
    finally:
        cursor.close()
        conn.close()


def registrar_entrada():
    """Registra a entrada de um veículo no banco de dados."""
    ocupadas = contar_vagas_ocupadas()
    if ocupadas >= TOTAL_VAGAS:
        print("Estacionamento lotado! Entrada recusada.")
        return

    if not dentro_do_horario():
        print(f"Estacionamento fechado! Funcionamos das {HORA_ABERTURA}h às {HORA_FECHAMENTO}h.")
        return

    nome_veiculo = input("Modelo/Nome do veículo: ").strip()
    if not nome_veiculo:
        print("Nome do veículo não pode ficar vazio!")
        return

    placa = input("Placa do veículo (7 caracteres, ex: ABC1D23): ").strip().upper()
    if len(placa) != 7:
        print("Placa inválida! Deve conter exatamente 7 caracteres.")
        return

    conn = conectar()
    if not conn:
        print("Erro ao conectar com o banco de dados.")
        return

    try:
        cursor = conn.cursor()

        # Verifica se o veículo já está dentro do estacionamento
        cursor.execute(
            "SELECT id FROM movimentacoes WHERE placa = %s AND data_saida IS NULL",
            (placa,)
        )
        if cursor.fetchone():
            print(f"O veículo de placa {placa} já consta como estacionado!")
            return

        # Insere a entrada no banco (data_entrada é preenchida automaticamente pelo MySQL)
        sql = "INSERT INTO movimentacoes (nome_veiculo, placa) VALUES (%s, %s)"
        cursor.execute(sql, (nome_veiculo, placa))
        conn.commit()

        vagas_restantes = TOTAL_VAGAS - (ocupadas + 1)
        print("\nEntrada registrada com sucesso!")
        print(f"Veículo: {nome_veiculo} | Placa: {placa}")
        print(f"Vagas disponíveis: {vagas_restantes}\n")
    except Exception as e:
        print(f"Erro ao registrar entrada: {e}")
    finally:
        cursor.close()
        conn.close()


def registrar_saida():
    """Registra a saída do veículo, calcula o tempo e atualiza o valor no banco."""
    ocupadas = contar_vagas_ocupadas()
    if ocupadas <= 0:
        print("Não há veículos estacionados. Saída recusada.")
        return

    placa = input("Digite a placa do veículo para saída: ").strip().upper()
    if len(placa) != 7:
        print("Placa inválida! Deve conter 7 caracteres.")
        return

    conn = conectar()
    if not conn:
        print("Erro ao conectar com o banco de dados.")
        return

    try:
        cursor = conn.cursor()

        # Busca o registro ativo do veículo
        sql_busca = """
            SELECT id, nome_veiculo, data_entrada
            FROM movimentacoes
            WHERE placa = %s AND data_saida IS NULL
            ORDER BY id DESC LIMIT 1
        """
        cursor.execute(sql_busca, (placa,))
        registro = cursor.fetchone()

        if not registro:
            print(f"Nenhum veículo estacionado encontrado com a placa {placa}.")
            return

        mov_id, nome_veiculo, data_entrada = registro
        data_saida = datetime.now()

        # Pergunta as horas e repete até receber um inteiro positivo
        horas = 0
        horas_validas = False
        while not horas_validas:
            texto = input("Tempo de permanência (horas inteiras): ")
            try:
                horas = int(texto)
            except ValueError:
                print("Valor inválido! Digite apenas números inteiros (ex: 2).")
            else:
                if horas <= 0:
                    print("Valor inválido! O tempo deve ser maior que zero.")
                else:
                    horas_validas = True

        valor = fin.calcular_cobranca(horas)

        # Atualiza o registro com a saída, horas e valor
        sql_update = """
            UPDATE movimentacoes
            SET data_saida = %s, horas = %s, valor = %s
            WHERE id = %s
        """
        cursor.execute(sql_update, (data_saida, horas, valor, mov_id))
        conn.commit()

        print("\n---- COMPROVANTE DE SAÍDA ----")
        print(f"Veículo: {nome_veiculo} | Placa: {placa}")
        print(f"Entrada: {data_entrada.strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Saída:   {data_saida.strftime('%d/%m/%Y %H:%M:%S')}")
        print(f"Permanência: {horas} hora(s)")
        print(f"Total a pagar: {fin.formatar_moeda(valor)}")
        print("-----------------------------------\n")
    except Exception as e:
        print(f"Erro ao registrar saída: {e}")
    finally:
        cursor.close()
        conn.close()


def cancelar_entrada():
    """Remove um registro de entrada ativo caso tenha sido lançado por engano (Opção 7)."""
    placa = input("Digite a placa do veículo para cancelar a entrada: ").strip().upper()
    if len(placa) != 7:
        print("Placa inválida! Deve conter 7 caracteres.")
        return

    conn = conectar()
    if not conn:
        print("Erro ao conectar com o banco de dados.")
        return

    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome_veiculo FROM movimentacoes WHERE placa = %s AND data_saida IS NULL",
            (placa,)
        )
        registro = cursor.fetchone()

        if not registro:
            print(f"Nenhum veículo ativo encontrado com a placa {placa}.")
            return

        mov_id, nome_veiculo = registro
        confirmacao = input(f"Confirmar cancelamento de {nome_veiculo} ({placa})? (S/N): ").strip().upper()
        if confirmacao == "S":
            cursor.execute("DELETE FROM movimentacoes WHERE id = %s", (mov_id,))
            conn.commit()
            print("Registro de entrada cancelado e removido do banco com sucesso!")
        else:
            print("Operação cancelada.")
    except Exception as e:
        print(f"Erro ao cancelar entrada: {e}")
    finally:
        cursor.close()
        conn.close()
