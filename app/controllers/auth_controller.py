from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app import db
from app.models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        if not nome or not email or not senha:
            flash("Preencha todos os campos.", "danger")
        elif User.query.filter_by(email=email).first():
            flash("E-mail já cadastrado no sistema.", "danger")
        else:
            usuario = User(nome=nome, email=email)
            usuario.definir_senha(senha)
            db.session.add(usuario)
            db.session.commit()
            flash("Conta criada com sucesso! Faça seu login.", "success")
            return redirect(url_for("auth.login"))

    return render_template("cadastro.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")
        usuario = User.query.filter_by(email=email).first()

        if usuario and usuario.verificar_senha(senha):
            session.clear()
            session["user_id"] = usuario.id
            session["user_nome"] = usuario.nome
            session["user_tipo"] = usuario.tipo_usuario
            flash(f"Bem-vindo(a), {usuario.nome}!", "success")
            return redirect(url_for("user.index"))

        flash("Credenciais inválidas. Verifique seu e-mail e senha.", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sessão encerrada com sucesso.", "info")
    return redirect(url_for("auth.login"))
