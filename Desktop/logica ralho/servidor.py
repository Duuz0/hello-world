from sqlite3 import Cursor
import mysql.connector

try:
    cnx = mysql.connector.connect(
        host="192.168.0.3",
        user="root",
        password="JABA123",
        #database="DAL1149"
    )
    if cnx.is_connected():
        db_info = cnx.get_server_info()
        print("Conectado ao servidor Mysql",db_info)
        cursor = cnx.cursor()
        cursor.execute("CREATE DATABASE EDUARDO") #crie o banco com o nome do seu ra sem os zeros
        print("Base de dados criada com sucesso")
    
except mysql.connector.Error as erro:
    print(f"Erro ao conectar: {erro}")

    if cnx.is_connected():
        #cursor.close()
        cnx.close()
        print("Conexão com Mysql desfeita")
