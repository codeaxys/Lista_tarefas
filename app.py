from flask import Flask,render_template,url_for,request,redirect
from db import db
from models import Usuario,Categoria,Nota,Tarefa, Informação

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:/// database.db"
db.init_app(app)


@app.route("/", methods=['GET', 'POST'])
def home():
    categorias = db.session.query(Categoria).all()
    return render_template('home.html',categoria=categorias)

@app.route("/cadastrarTarefa", methods=['GET', 'POST'])
def cadastrarTarefa():
    categoria = db.session.query(Categoria).all()
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        data = request.form['data']
        categoria_id = request.form['categoria']

        tarefa = Tarefa(nome=nome,descricao=descricao,data=data,categoria_id=categoria_id)
        db.session.add(tarefa)
        db.session.commit()
        return redirect(url_for('home'))
    
    return render_template('cadastrar_tarefa.html',categoria=categoria)

@app.route("/cadastrarCategoria", methods=['GET', 'POST'])
def cadastrarCategoria():
    if request.method == 'POST':
        nome = request.form['nome']
 

        categoria = Categoria(nome=nome)
        db.session.add(categoria)
        db.session.commit()
        return redirect(url_for('home'))
    
    return render_template('cadastrar_categoria.html')
@app.route('/listar_tarefa/<int:id>')
def listarTarefa(id):

    tarefa = db.session.query(Tarefa).filter_by(id=id).first()
    notas = db.session.query(Nota).all()
    return render_template('listar_tarefa.html',tarefa=tarefa, notas=notas)
@app.route('/listar_nota/<int:id>')
def listarNota(id):

    nota = db.session.query(Nota).filter_by(id=id).first()
    informacoes = db.session.query(Informação).all()
    return render_template('listar_nota.html',informacoes=informacoes, nota=nota)

@app.route("/cadastrar_nota/<int:tarefa_id>", methods=['GET', 'POST'])
def cadastrarNota(tarefa_id):
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        data = request.form['data']

        nota = Nota(nome=nome,descricao=descricao,data=data,tarefa_id=tarefa_id)
        db.session.add(nota)
        db.session.commit()
        return redirect(url_for('listarTarefa', id=tarefa_id))
    
    return render_template('cadastrar_nota.html')

@app.route("/adicionar_informaçao/<int:nota_id>", methods=['GET', 'POST'])
def AdicionarInfo(nota_id):
    if request.method == 'POST':
        nome = request.form['nome']
        informacao = request.form['descricao']
        info = Informação(nome=nome,informacao=informacao,nota_id=nota_id)
        db.session.add(info)
        db.session.commit()
        return redirect(url_for('listarNota', id=nota_id))
    
    return render_template('adicionar_info.html')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0')

