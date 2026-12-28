import sqlite3
from pathlib import Path

#Caminho do meu arquivo (__file__).parente siginifica justamente esse caminho deste arquivo 
ROOT_DIR = Path(__file__).parent

#nomes do banco de dados, local que ele sera criado (então ele cria dentro da aula 205 um banco de dados com o nome db e a extensão sqlite3)
#minha tabela recebe o nome de customers
DB_NAME = 'db.sqlite3'
DB_FILE = ROOT_DIR / DB_NAME
TABLE_NAME = 'customers'

#cria a conexão entre o banco de dados
connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

#Cria a tabela se ela não existir
cursor.execute(
    f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}'
    '('
    'id INTEGER PRIMARY KEY AUTOINCREMENT,'
    'name TEXT,'
    'weight REAL'
    ')'
)
connection.commit()

#registrar valores na tabela de forma segura (evitar sql injection)
sql = (
    f'INSERT INTO {TABLE_NAME} '
    '(name, weight)'
    'VALUES'
    '(?, ?)' 
)

print(sql)

cursor.execute(sql, ["Panda", 20])
connection.commit()

cursor.close()
connection.close()