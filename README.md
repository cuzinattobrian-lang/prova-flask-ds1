# Sistema de Gestão de Produtos — Avaliação Final DS1

## 1. Descrição do sistema e tecnologias

Sistema web de cadastro de produtos com categorias. Permite **cadastrar, listar,
editar, buscar (por nome, em ordem alfabética) e excluir** produtos, com upload de
foto. Os dados ficam salvos em um banco relacional (não se perdem ao reiniciar o servidor).

**Principais recursos**
- Relação 1:N: uma `Categoria` possui vários `Produtos`.
- Banco criado automaticamente, já com categorias iniciais.
- Validações: nome com no mínimo 3 caracteres, preço válido e maior que zero, categoria válida e extensão de imagem permitida (`png`, `jpg`, `jpeg`, `gif`).
- Imagem padrão (`static/uploads/padrao.png`) para produtos sem foto.
- Ao trocar a foto ou excluir o produto, o arquivo antigo é removido do disco (a `padrao.png` é sempre preservada).

**Tecnologias:** Python 3, Flask, Flask-SQLAlchemy (SQLAlchemy ORM), SQLite, HTML/CSS (Jinja2), Git/GitHub.

**Estrutura de pastas**
```
prova_flask_ds1/
├── app.py              # configuração do Flask, banco e carga inicial
├── models.py           # tabelas Categoria e Produto
├── routes.py           # rotas (CRUD, busca, validações)
├── requirements.txt    # dependências
├── .gitignore
├── README.md
├── templates/
│   ├── base.html
│   ├── index.html
│   └── editar.html
└── static/
    └── uploads/
        └── padrao.png
```

## 2. Como rodar o projeto localmente

```bash
# 1. Clone o repositório e entre na pasta
git clone https://github.com/cuzinattobrian-lang/prova-flask-ds1.git
cd prova-flask-ds1

# 2. (Opcional, recomendado) crie e ative um ambiente virtual
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute a aplicação
python app.py
```

Abra no navegador: **http://127.0.0.1:5000**

O arquivo `banco.db` e as categorias iniciais são criados automaticamente na primeira execução.

## 3. Comandos Git utilizados (comentados)

```bash
git init                          # inicializa um repositório Git na pasta do projeto
git status                        # mostra quais arquivos foram alterados / ainda não rastreados
git add .                         # adiciona todos os arquivos ao commit (respeitando o .gitignore)
git commit -m "Avaliação final DS1: CRUD Flask com SQLAlchemy"   # registra o commit com uma mensagem
git branch -M main                # renomeia a branch principal para "main"
git remote add origin https://github.com/cuzinattobrian-lang/prova-flask-ds1.git   # liga a pasta ao repositório do GitHub
git push -u origin main           # envia o commit para o GitHub (e define "origin main" como padrão)
```

> Antes do `git push`, crie o repositório **público** `prova-flask-ds1` (vazio) no GitHub.
