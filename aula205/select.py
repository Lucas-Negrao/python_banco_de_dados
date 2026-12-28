import sqlite3
from main import DB_FILE, TABLE_NAME

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

cursor.execute(f'SELECT * FROM {TABLE_NAME} LIMIT 1') #LIMIT limita quantas linhas você quer pegar, também é possível fazer isso com fatchone

for row in cursor.fetchall():
    print(row)

cursor.close()
connection.close()