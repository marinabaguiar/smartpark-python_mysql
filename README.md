# SmartPark

O SmartPark é um sistema de controle de estacionamento no terminal, desenvolvido em Python e integrado ao MySQL, para a disciplina de Programação em Linguagem Estruturada da Unifacisa (Fase 2). O sistema registra entradas e saídas de veículos, acompanha as vagas e apresenta relatórios de ocupação e faturamento. Os dados ficam salvos de forma permanente no banco.

## Integrantes

- Marina Xavier Barbosa Aguiar
- Danielle Stefhane dos Santos Ataide
- Jhonata Lopes Bezerra de Araújo

## Funcionalidades

- Registrar a entrada de veículos (modelo e placa), com controle de lotação e do horário de funcionamento.
- Registrar a saída, com validação das horas, cálculo da cobrança e comprovante.
- Consultar vagas ocupadas e disponíveis e a taxa de ocupação.
- Consultar o faturamento (total, número de saídas e média por saída).
- Exibir o relatório geral de movimentações.
- Consultar a tabela de preços (simulação de 1 a 5 horas).
- Cancelar uma entrada lançada por engano (opção 7).
- Encerrar o sistema com um resumo final.

## Regras do estacionamento

- Capacidade máxima: 20 veículos.
- Tarifa: R$ 5,00 por hora.
- Funcionamento: das 06h às 22h.
- Permanência mínima cobrada: 1 hora.

## Requisitos

- Python 3.10 ou superior (o projeto usa `match...case`).
- MySQL Server 8.x.
- Biblioteca `mysql-connector-python`.
- HeidiSQL (opcional), para visualizar o banco.

## Banco de dados

- Banco: `db_smartpark`.
- Tabela: `movimentacoes`.
- Host: `127.0.0.1`, porta `3306`.

| Coluna | Descrição |
|---|---|
| `id` | Identificador da movimentação (automático) |
| `nome_veiculo` | Modelo do veículo |
| `placa` | Placa do veículo |
| `data_entrada` | Data e hora da entrada (automática) |
| `data_saida` | Data e hora da saída; fica `NULL` enquanto o veículo está no estacionamento |
| `horas` | Horas de permanência |
| `valor` | Valor cobrado |

## Como executar

1. Instale o MySQL Server e crie a senha do usuário `root`.
2. Execute o conteúdo de `banco.sql` no HeidiSQL (ou no MySQL Workbench) para criar o banco e a tabela.
3. Instale o conector:

```bash
python -m pip install mysql-connector-python
```

4. Na pasta do projeto, crie o arquivo `senha_local.py` com a sua senha do MySQL (ele não é enviado ao GitHub):

```python
SENHA = "sua_senha"
```

5. Execute o sistema:

```bash
python main.py
```

## Organização do projeto

- `main.py`: menu principal do sistema.
- `config.py`: constantes do estacionamento e dados de conexão com o banco.
- `conexao.py`: função `conectar()`, que abre a conexão com o MySQL.
- `movimentacao.py`: entrada, saída e cancelamento de veículos (INSERT, UPDATE, DELETE e SELECT).
- `financeiro.py`: cálculo da cobrança e formatação de valores em reais.
- `relatorios.py`: vagas, faturamento, relatório geral, resumo final e tabela de preços (SELECT).
- `banco.sql`: script de criação do banco e da tabela.

## Divisão do trabalho

- Marina: `main.py`, `config.py`, `conexao.py` e `banco.sql`.
- Jhonata: `movimentacao.py` e `financeiro.py`.
- Danielle: `relatorios.py` e `README.md`.