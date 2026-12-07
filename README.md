# SmartPark

O SmartPark é um sistema de estacionamento desenvolvido em Python e MySQL para a disciplina de Programação em Linguagem Estruturada da Unifacisa. O sistema registra entradas e saídas de veículos, acompanha as vagas e apresenta relatórios de ocupação e faturamento.

**Integrantes:** Marina Xavier Barbosa Aguiar, Danielle Stefhane dos Santos Ataide e Jhonata Lopes Bezerra de Araújo.

## Funcionalidades

- Registrar entradas e saídas de veículos.
- Controlar a lotação e o horário de funcionamento.
- Calcular a cobrança e emitir comprovante de saída.
- Consultar vagas ocupadas e disponíveis.
- Consultar faturamento e relatório geral.
- Consultar a tabela de preços.

## Regras do estacionamento

- Capacidade máxima: 20 veículos.
- Tarifa: R$ 5,00 por hora.
- Funcionamento: das 06h às 22h.
- Permanência mínima cobrada: 1 hora.

## Tecnologias

- Python 3.10 ou superior.
- MySQL Server 8.0.46.
- mysql-connector-python.
- HeidiSQL para visualizar o banco local.

## Banco de dados MySQL

- Banco: `db_smartpark`.
- Tabela: `movimentacoes`.
- Host local: `127.0.0.1`.
- Porta: `3306`.

A tabela `movimentacoes` contém as colunas:

| Coluna | Descrição |
|---|---|
| `id` | Identificador da movimentação |
| `nome_veiculo` | Nome do veículo |
| `placa` | Placa do veículo |
| `data_entrada` | Data e hora da entrada |
| `data_saida` | Data e hora da saída; fica `NULL` enquanto o veículo está no estacionamento |
| `horas` | Horas de permanência |
| `valor` | Valor cobrado |

Use a conta MySQL configurada localmente. Não escreva a senha neste arquivo nem a envie ao GitHub. O código de conexão do grupo fornece acesso ao banco para os módulos Python.

## Instalação do conector

Instale o conector no interpretador Python do projeto:

```bash
python -m pip install mysql-connector-python
```

## Organização do projeto

- `main.py`: menu principal do sistema.
- `config.py`: capacidade, tarifa e horários.
- `movimentacao.py` e `financeiro.py`: módulos da versão inicial em Python.
- `movimentacao_sql.py` e `financeiro_sql.py`: módulos da Fase 2 que registram e calculam movimentações usando o MySQL.
- `relatorios.py`: mostra os relatórios e consulta o MySQL quando não recebe os valores como argumentos.

## Como executar

Execute `main.py` pelo PyCharm ou, na pasta do projeto, rode:

```bash
python main.py
```

## Teste da Fase 2

Resultado esperado: 3 entradas, 2 saídas, 1 veículo dentro e R$ 25,00 de faturamento. O resultado só deve ser informado depois de executar o teste do projeto.

## Divisão do trabalho

- Marina: `main.py` e `config.py`.
- Jhonata: `movimentacao.py`, `financeiro.py` e os módulos SQL da Fase 2.
- Danielle: `relatorios.py` e `README.md`.
