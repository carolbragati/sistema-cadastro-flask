import sqlite3

def inserir_usuario(login, senha_hash):
    conexao = sqlite3.connect("sistema.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO usuarios (login, senha) VALUES (?, ?)",
        (login, senha_hash)
    )
    conexao.commit()
    conexao.close()

def buscar_usuario(login):
    conexao = sqlite3.connect("sistema.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, login, senha FROM usuarios WHERE login = ?", (login,))
    usuario = cursor.fetchone()
    conexao.close()
    return usuario