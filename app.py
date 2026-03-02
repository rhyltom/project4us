from flask import Flask, render_template

app = Flask(__name__)

# Lista de projetos (simulação de base de dados)
projetos_lista = [
    {
        "titulo": "Website Portefólio",
        "descricao": "Site pessoal feito em PHP e MySQL."
    },
    {
        "titulo": "Sistema de Login",
        "descricao": "Sistema de autenticação com sessões."
    },
    {
        "titulo": "App Python Flask",
        "descricao": "Primeira web app dinâmica em Python."
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/projetos")
def projetos():
    return render_template("projetos.html", projetos=projetos_lista)

if __name__ == "__main__":
    app.run(debug=True)