
import mysql.connector
from mysql.connector import Error

try:
    cnx = mysql.connector.connect(
        host = "192.168.0.3",
        user = "root",
        password = "JABA123",
        database = "EDUARDO"
    )
    cursor = cnx.cursor()
    tabela_emprestimo = """CREATE TABLE emprestimo (
                        id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
                        aluno_id INT,
                        livro_id INT,
                        data_pedido DATE,
                        FOREIGN KEY (aluno_id) REFERENCES aluno (id), -- Definição da chave estrangeira,
                        FOREIGN KEY (livro_id) REFERENCES livro (id)
                        )
                         """