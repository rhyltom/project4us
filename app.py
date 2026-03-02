from flask import Flask, render_template, abort

app = Flask(__name__)

projetos_lista = [
    {
        "id": 1,
        "titulo": "Website Portefólio",
        "descricao": "Site pessoal feito em PHP e MySQL.",
        "detalhes": "Projeto com sistema de login, painel admin e base de dados."
    },
    {
        "id": 2,
        "titulo": "Sistema de Login",
        "descricao": "Sistema de autenticação com sessões.",
        "detalhes": "Login com validação, hashing de password e sessões seguras."
    },
    {
        "id": 3,
        "titulo": "App Python Flask",
        "descricao": "Primeira web app dinâmica em Python.",
        "detalhes": "Aplicação com rotas dinâmicas, templates e estrutura profissional."
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/projetos")
def projetos():
    return render_template("projetos.html", projetos=projetos_lista)

@app.route("/projetos/<int:id>")
def detalhe_projeto(id):
    projeto = next((p for p in projetos_lista if p["id"] == id), None)

    if projeto is None:
        abort(404)

    return render_template("detalhe.html", projeto=projeto)

if __name__ == "__main__":
    app.run(debug=True)