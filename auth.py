from flask import Blueprint, render_template, redirect, url_for, request, flash, jsonify
from flask_login import login_user, logout_user, login_required
from extensions import db, bcrypt, login_manager
from models import Docente, Carrera
from datetime import datetime

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@login_manager.user_loader
def load_user(user_id):
    return Docente.query.get(int(user_id))

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = Docente.query.filter_by(email=email).first()
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("dashboard.home"))
        else:
            flash("Credenciales inválidas", "danger")
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        nombre = request.form["nombre"]
        numero_nomina = request.form["numero_nomina"]
        carrera_id = request.form["carrera_id"]
        institucion = request.form["institucion"]
        materia_impartida = request.form["materia_impartida"]
        email = request.form["email"]
        password = bcrypt.generate_password_hash(request.form["password"]).decode("utf-8")

        if Docente.query.filter_by(email=email).first():
            flash("El email ya está registrado", "warning")
            return redirect(url_for("auth.register"))

        new_docente = Docente(
            nombre=nombre,
            numero_nomina=numero_nomina,
            carrera_id=carrera_id,
            institucion=institucion,
            materia_impartida=materia_impartida,
            email=email,
            password=password
        )
        db.session.add(new_docente)
        db.session.commit()
        flash("Registro exitoso. Ahora puedes iniciar sesión.", "success")
        return redirect(url_for("auth.login"))
        
    return render_template("register.html")

@auth_bp.route('/carreras/<institucion>')
def get_carreras(institucion):
    carreras = Carrera.query.filter_by(institucion=institucion).all()
    carreras_list = [{"id": carrera.id, "nombre": carrera.nombre} for carrera in carreras]
    return jsonify({"carreras": carreras_list})

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Has cerrado sesión exitosamente.", "info")
    return redirect(url_for("auth.login"))