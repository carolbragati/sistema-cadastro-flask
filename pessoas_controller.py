from flask import Blueprint, request, render_template
import pessoas_servico

pessoas = Blueprint("pessoas", __name__)


@pessoas.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        telefone = request.form["telefone"]
        cidade = request.form["cidade"]
        return pessoas_servico.cadastrar_pessoa(nome, email, telefone, cidade)
    return render_template("cadastro.html")


@pessoas.route("/pessoas")
def listar_pessoas():
    lista = pessoas_servico.listar_pessoas()

    html = "<h1>Pessoas cadastradas</h1>"
    for pessoa in lista:
        html += f"<p>{pessoa[0]} - {pessoa[1]} - {pessoa[2]} - {pessoa[3]} - {pessoa[4]}</p>"
    return html