import mysql.connector
import config


def conectar():
    return mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USUARIO,
        password=config.DB_SENHA,
        database=config.DB_NOME
    )