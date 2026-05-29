from gerenciador import app
from flask import render_template, url_for


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/gerenciador/')
def gerenciador():
    return render_template('gerenciador.html')


@app.route('/tarefa/')
def tarefa():
    return render_template('tarefas.html')