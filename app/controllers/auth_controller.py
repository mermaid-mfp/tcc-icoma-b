from flask import Blueprint, render_template, request, flash, redirect, url_for, session, jsonify
from app.services.auth_service import AuthService
from services.firebase_auth import sign_in, google_sign_in

auth_bp = Blueprint('auth', __name__)
auth_service = AuthService()


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        senha = request.form.get("password", "")

        resultado = sign_in(email, senha)

        if isinstance(resultado, dict) and "idToken" in resultado:
            session["user"] = resultado["localId"]
            session["email"] = email
            return redirect(url_for("dashboard"))

        return render_template("login/login.html", error="E-mail ou senha inválidos.")

    return render_template("login/login.html")


@auth_bp.route("/auth/google", methods=["POST"])
def google_login():
    id_token = (request.get_json(silent=True) or {}).get("idToken")

    if not id_token:
        return jsonify(error="Token não enviado."), 400

    user = google_sign_in(id_token)

    if not user:
        return jsonify(error="Não foi possível validar o login com o Google."), 401

    session["user"] = user["localId"]
    session["email"] = user["email"]
    return jsonify(redirect=url_for("dashboard"))


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nome = request.form.get('nome') or request.form.get('name')
        email = request.form.get('email')
        senha = request.form.get('senha') or request.form.get('password')
        confirma_senha = request.form.get('confirma_senha') or request.form.get('confirmPassword')

        try:
            success, message = auth_service.register_user(nome, email, senha, confirma_senha)
            if success:
                flash(message, 'success')
                return redirect(url_for('auth.login'))
            flash(message, 'error')
        except ValueError as ve:
            flash(str(ve), 'error')
        except Exception as e:
            flash(str(e), 'error')

    return render_template('login/register.html', site='boralucrar.com.br')