# config.py
# Constantes do SmartPark: valores fixos que o sistema usará!

CAPACIDADE_MAXIMA = 20    # Total de vagas do estacionamento
TARIFA_POR_HORA = 5.00    # Valor cobrado por hora, em reais
HORA_ABERTURA = 6         # Estacionamento abre às 06h
HORA_FECHAMENTO = 22      # Estacionamento fecha às 22h
PERMANENCIA_MINIMA = 1    # Mínimo de horas cobradas

# Dados de conexão com o MySQL
from senha_local import SENHA

DB_HOST = "127.0.0.1"
DB_USUARIO = "root"
DB_SENHA = SENHA
DB_NOME = "db_smartpark"