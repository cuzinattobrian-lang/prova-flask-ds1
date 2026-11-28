import os
import math
import uuid
from flask import render_template, request, redirect, flash, url_for
from app import app
from models import db, Categoria, Produto

# Extensões de imagem aceitas
EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "gif"}
IMAGEM_PADRAO = "padrao.png"


# ---------------------------------------------------------------
# FUNÇÕES AUXILIARES
# ---------------------------------------------------------------
def extensao_permitida(nome_arquivo):
    """True se o arquivo tem uma das extensões permitidas."""
    if "." not in nome_arquivo:
        return False
    return nome_arquivo.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS


def converter_preco(texto):
    """Converte o texto do formulário em float. Retorna None se for inválido."""
    try:
        valor = float((texto or "").strip().replace(",", "."))
    except ValueError:
        return None
    if math.isnan(valor) or math.isinf(valor):
        return None
    return valor


def salvar_imagem(arquivo):
    """Salva a imagem em static/uploads com nome único e devolve esse nome."""
    extensao = arquivo.filename.rsplit(".", 1)[1].lower()
    nome_final = f"{uuid.uuid4().hex}.{extensao}"
    arquivo.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_final))
    return nome_final


def remover_imagem(nome_imagem):
    """Apaga a imagem do disco, nunca apagando a padrao.png."""
    if not nome_imagem or nome_imagem == IMAGEM_PADRAO:
        return
    caminho = os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem)
    if os.path.exists(caminho):
        os.remove(caminho)


def validar_formulario():
    """
    Valida os campos do formulário (cadastro e edição).
    Retorna (erros, nome, preco, categoria, arquivo).
    """
    erros = []
    nome = request.form.get("nome", "").strip()
    preco = converter_preco(request.form.get("preco", ""))
    arquivo = request.files.get("foto")

    if len(nome) < 3:
        erros.append("O nome do produto deve ter pelo menos 3 caracteres.")

    if preco is None:
        erros.append("Preço inválido: informe um número (ex.: 19.90).")
    elif preco <= 0:
        erros.append("O preço deve ser maior que zero.")

    categoria = None
    try:
        categoria = db.session.get(Categoria, int(request.form.get("categoria_id", "")))
    except ValueError:
        pass
    if categoria is None:
        erros.append("Selecione uma categoria válida.")

    if arquivo and arquivo.filename != "" and not extensao_permitida(arquivo.filename):
        erros.append("Extensão de imagem não permitida. Use: png, jpg, jpeg ou gif.")

    return erros, nome, preco, categoria, arquivo


# ---------------------------------------------------------------
# ROTAS
# ---------------------------------------------------------------
@app.route("/")
def index():
    busca = request.args.get("busca", "").strip()

    consulta = Produto.query
    if busca:
        consulta = consulta.filter(Produto.nome.ilike(f"%{busca}%"))
    produtos = consulta.order_by(Produto.nome).all()  # ordem alfabética

    categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template("index.html", produtos=produtos,
                           categorias=categorias, busca=busca)


@app.route("/salvar", methods=["POST"])
def salvar():
    erros, nome, preco, categoria, arquivo = validar_formulario()

    if erros:
        for erro in erros:
            flash(erro, "danger")
        return redirect(url_for("index"))

    nome_imagem = IMAGEM_PADRAO
    if arquivo and arquivo.filename != "":
        nome_imagem = salvar_imagem(arquivo)

    novo = Produto(nome=nome, preco=preco, imagem=nome_imagem,
                   categoria_id=categoria.id)
    db.session.add(novo)
    db.session.commit()

    flash("Produto cadastrado com sucesso!", "success")
    return redirect(url_for("index"))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    produto = db.get_or_404(Produto, id)

    if request.method == "POST":
        erros, nome, preco, categoria, arquivo = validar_formulario()

        if erros:
            for erro in erros:
                flash(erro, "danger")
            return redirect(url_for("editar", id=id))

        imagem_antiga = None
        if arquivo and arquivo.filename != "":
            imagem_antiga = produto.imagem
            produto.imagem = salvar_imagem(arquivo)

        produto.nome = nome
        produto.preco = preco
        produto.categoria_id = categoria.id
        db.session.commit()

        # Só remove a foto antiga do disco depois de o banco ser atualizado
        remover_imagem(imagem_antiga)

        flash("Produto atualizado com sucesso!", "success")
        return redirect(url_for("index"))

    categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template("editar.html", produto=produto, categorias=categorias)


@app.route("/excluir/<int:id>")
def excluir(id):
    produto = db.get_or_404(Produto, id)
    imagem = produto.imagem

    db.session.delete(produto)
    db.session.commit()

    remover_imagem(imagem)  # apaga o arquivo (a padrao.png é preservada)

    flash("Produto excluído com sucesso!", "success")
    return redirect(url_for("index"))
