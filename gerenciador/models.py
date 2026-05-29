from gerenciador import database
from datetime import datetime

class Usuario(database.Model):
    id_usuario = database.Column(database.Integer, primary_key=True)
    nome = database.Column(database.String(), nullable=False)
    email = database.Column(database.String(), nullable=False)
    password = database.Column(database.String, nullable=False)

class Cargos(database.Model):
    id_cargo = database.Column(database.Integer, primary_key=True)
    nome_cargo = database.Column(database.String(), nullable=False)


class Tarefa(database.Model):
    id_tarefa = database.Column(database.Integer, primary_key=True)
    descricao = database.Column(database.String(250), nullable=False)
    data_criacao = database.Column(database.DateTime, nullable=False, default=datetime.utcnow)
    status = database.Column(database.String(), nullable=False)
    entregaATV = database.Column(database.Boolean, nullable=False, default=False)
    prioridade = database.Column(database.Integer, nullable=False, default=0)

    id_usuario = database.Column(database.Integer, database.ForeignKey('usuario.id_usuario'), nullable=False)
    id_cargo = database.Column(database.Integer, database.ForeignKey('cargos.id_cargo'), nullable=False)



