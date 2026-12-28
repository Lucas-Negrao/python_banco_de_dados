import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent

DB_NAME = 'db.sqlite3'
DB_FILE = ROOT_DIR / DB_NAME
TABLE_NAME = 'customers'

if __name__ == '__main__':
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    # cria a tabela se ela não existe
    cursor.execute(
        f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}'
        '('
        'id INTEGER PRIMARY KEY AUTOINCREMENT,'
        'name TEXT,'
        'weight REAL'
        ')'
    )

    connection.commit()

    # registrar valores no costumers da tabela
    # executa apenas um valor
    cursor.execute(
        f'INSERT INTO {TABLE_NAME} (id, name, weight)'
        'VALUES (NULL, "Panda", 100)'
    )


    connection.commit()

    # Registra varios valores
    cursor.execute(
        f'INSERT INTO {TABLE_NAME} (id, name, weight)'
        'VALUES (NULL, "Panda", 100), (NULL, "Lucas", 99)'
    )

    connection.commit()

    cursor.close()
    connection.close()
