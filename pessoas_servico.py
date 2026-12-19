import pessoas_repositorio

def cadastrar_pessoa(nome, email, telefone, cidade):
    if not telefone.isdigit():
        return "Telefone deve conter apenas números"
    if len(telefone) < 10 or len(telefone) > 11:
        return "DDD + número (10 ou 11 dígitos)"
    pessoas_repositorio.inserir_pessoa(nome, email, telefone, cidade)
    return "Cadastrado"

def listar_pessoas():
    return pessoas_repositorio.buscar_pessoas()
