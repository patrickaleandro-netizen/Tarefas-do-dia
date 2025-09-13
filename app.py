import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tarefas = []

@app.route("/")
def index():
    return render_template("index.html", tarefas=tarefas)

@app.route("/add", methods=["POST"])
def add():
    tarefa = request.form.get("tarefa")
    if tarefa:
        tarefas.append({"nome": tarefa, "concluida": False})
    return redirect(url_for("index"))

@app.route("/concluir/<int:index>")
def concluir(index):
    if 0 <= index < len(tarefas):
        tarefas[index]["concluida"] = True
    return redirect(url_for("index"))

@app.route("/apagar/<int:index>")
def apagar(index):
    if 0 <= index < len(tarefas):
        tarefas.pop(index)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)

    