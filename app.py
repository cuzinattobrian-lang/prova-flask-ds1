import os
from flask import Flask
from models import db, Categoria

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.secret_key = "avaliacao_final_ds1"

# Pasta de uploads (caminho absoluto para funcionar de qualquer lugar)
app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "static", "uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Configuração do SQLite + SQLAlchemy (arquivo banco.db na raiz do projeto)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "banco.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

from routes import *  # noqa: E402,F401  (as rotas precisam do "app" já criado)

# Cria o banco/tabelas automaticamente e garante pelo menos 3 categorias
with app.app_context():
    db.create_all()
    if Categoria.query.count() == 0:
        db.session.add_all([
            Categoria(nome="Eletrônicos"),
            Categoria(nome="Alimentos"),
            Categoria(nome="Vestuário"),
            Categoria(nome="Livros"),
        ])
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)
