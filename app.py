from flask import Flask
from usuarios_controller import usuarios
from pessoas_controller import pessoas
app = Flask(__name__)
app.register_blueprint(usuarios)
app.register_blueprint(pessoas)

@app.route("/")
def bemvindo():
    return "Bem vindo!"


if __name__ == "__main__":
    app.run(debug=True)
