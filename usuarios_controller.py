from flask import Blueprint, request, render_template
import usuarios_servico

usuarios = Blueprint("usuarios", __name__)

@usuarios.route("/registrar", methods=["GET", "POST"])
def registrar():
    if request.method == "POST":
        login = request.form["login"]
        senha = request.form["senha"]
        return usuarios_servico.cadastrar_usuario(login, senha)
    return render_template("registrar.html")


@usuarios.route("/login", methods=["GET", "POST"])
def entrar():
    if request.method == "POST":
        login = request.form["login"]
        senha = request.form["senha"]
        if usuarios_servico.autenticar(login, senha):
            return "Login realizado!"
        else: 
            return "Login ou senha inválidos"
    return render_template("login.html")

     
    