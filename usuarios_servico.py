from werkzeug.security import generate_password_hash, check_password_hash
import usuarios_repositorio

def cadastrar_usuario(login, senha):
    if len(senha) < 6:
        return "A senha deve ter pelo menos 6 caracteres"
    if usuarios_repositorio.buscar_usuario(login):
        return "Esse login já existe"
    senha_hash = generate_password_hash(senha)
    usuarios_repositorio.inserir_usuario(login, senha_hash)
    return "Usuário cadastrado"

def autenticar(login, senha):
    usuario = usuarios_repositorio.buscar_usuario(login)
    if usuario is None:
        return False
    return check_password_hash(usuario[2], senha)