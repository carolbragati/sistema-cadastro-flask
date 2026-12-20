# Sistema de cadastro com Flask

Sistema de três camadas: frontend com telas de login e cadastro, backend intermediando os dados e as telas, e o banco de dados armazenando os usuários e as pessoas cadastradas. 

## Tecnologias
- Python
- Flask
- SQLite
- HTML e CSS
- JavaScript
- Bootstrap

## Organização em camadas
- **Repositório**: só faz consultas ao banco (`pessoas_repositorio.py`, `usuarios_repositorio.py`)
- **Serviço**: trata e valida os dados (`pessoas_servico.py`, `usuarios_servico.py`)
- **Controller**: recebe as chamadas e define as rotas do Flask (`pessoas_controller.py`, `usuarios_controller.py`)

## Como rodar
1. Instalar o Flask: `pip install flask`
2. Criar o banco: `python banco.py`
3. Ligar o servidor: `python app.py`

## Páginas 
- `/registrar`: Registra um novo usuário no banco.
- `/login`: Entra na conta de um usuário já cadastrado.
- `/cadastro`: Cadastra uma pessoa, com nome, email, telefone e cidade.
- `/pessoas`: Mostra as pessoas já cadastradas.

## Créditos
- Visual feito com [Bootstrap 5](https://getbootstrap.com/)
- A ilustração de fundo (`static/circuito.svg`) foi criada com ajuda de IA