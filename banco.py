import sqlite3

conexao = sqlite3.connect("sistema.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        login TEXT NOT NULL UNIQUE,
        senha TEXT NOT NULL
        )
        """)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS pessoas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT,
        telefone TEXT,
        cidade TEXT
        )
 """)
conexao.commit()
conexao.close()
print("Banco criado!")