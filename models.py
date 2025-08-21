from db import db
from flask_login import UserMixin
from datetime import datetime


class Usuario(UserMixin, db.Model):
    __tablename__ = "Usuario"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)


class Categoria(UserMixin, db.Model):
    __tablename__ = "Categoria"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    id_user = db.Column(db.Integer,db.ForeignKey('Usuario.id'))

    usuario = db.relationship('Usuario', backref='categorias')

class Tarefa(UserMixin, db.Model):
    __tablename__ = "Tarefa"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    data = db.Column(db.Text)
    categoria_id = db.Column(db.Integer,db.ForeignKey('Categoria.id'))

    categoria = db.relationship('Categoria', backref='tarefas')

class Nota(UserMixin, db.Model):
    __tablename__ = "Nota"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    data = db.Column(db.Text)
    tarefa_id = db.Column(db.Integer,db.ForeignKey('Tarefa.id'))

    tarefa = db.relationship('Tarefa', backref='notas')

class Informação(UserMixin, db.Model):
    __tablename__ = "Informação"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    informacao = db.Column(db.Text)
    nota_id = db.Column(db.Integer,db.ForeignKey('Nota.id'))

    nota = db.relationship('Nota', backref='informacoes')