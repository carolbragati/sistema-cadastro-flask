import sqlite3

def inserir_pessoa(nome, email, telefone, cidade):
    conexao = sqlite3.connect("sistema.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO pessoas (nome, email, telefone, cidade) VALUES (?, ?, ?, ?)",
        (nome, email, telefone, cidade)
    )
    conexao.commit()
    conexao.close()

def buscar_pessoas():
    conexao = sqlite3.connect("sistema.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, email, telefone, cidade FROM pessoas")
    pessoas = cursor.fetchall()
    conexao.close()
    return pessoas