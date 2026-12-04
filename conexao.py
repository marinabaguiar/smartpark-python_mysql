import mysql.connector
import config


def conectar():
    try:
        return mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USUARIO,
            password=config.DB_SENHA,
            database=config.DB_NOME
        )
    except mysql.connector.Error as err:
        print(err)