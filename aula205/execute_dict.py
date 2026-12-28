import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent
DB_NAME = 'db.sqlite3'
DB_FILE = ROOT_DIR / DB_NAME
TABLE_NAME = 'customers'

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

cursor.execute(
    f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}'
    '('
    'id INTEGER PRIMARY KEY AUTOINCREMENT,'
    'name TEXT'
    'weigth REAL'
    ')'
)

sql = (
    f' INSERT INTO {TABLE_NAME}'
    '(name, weight)'
    'VALUES'
    '(:name, :weight)'
)

cursor.execute(
    sql, 
    (
        {'name': "Matheus", 'weight': 30}
    )
)

cursor.executemany(
    sql, 
    (
        [{'name': "Negrão", 'weight': 40}, {'name':"Silva", 'weight': 50}]
    )
)

connection.commit()

cursor.close()
connection.close()

if __name__ == '__main__':
    print(sql)
