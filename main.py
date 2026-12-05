# main.py
# Aqui fica o menu principal do SmartPark e o que controla o programa.
# É o único arquivo que roda, os outros só são chamados por ele.

import movimentacao_sql as movimentacao
import relatorios as rel

# ---------- MENU ----------
while True:
    print("=" * 40)
    print("      SMARTPARK - SISTEMA")
    print("=" * 40)
    print("1 - Registrar entrada de veículo")
    print("2 - Registrar saída de veículo")
    print("3 - Consultar vagas disponíveis")
    print("4 - Consultar faturamento")
    print("5 - Relatório de movimentações")
    print("6 - Consultar tabela de preços")
    print("7 - Cancelar entrada")
    print("0 - Encerrar sistema")
    print("=" * 40)

    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            movimentacao.registrar_entrada()
        case "2":
            movimentacao.registrar_saida()
        case "3":
            rel.mostrar_vagas()
        case "4":
            rel.mostrar_faturamento()
        case "5":
            rel.mostrar_relatorio()
        case "6":
            rel.mostrar_tabela_precos()
        case "7":
            movimentacao.cancelar_entrada()
        case "0":
            # Mostra os totais antes de fechar o programa
            print("Encerrando o SmartPark. Resumo final:")
            rel.mostrar_resumo_final()
            print("Até logo!")
            break
        case _:
            print("Ops, essa opção não existe! Tenta um número do menu.")