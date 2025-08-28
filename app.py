from flask import Flask, redirect, url_for
from extensions import db, login_manager, bcrypt
from auth import auth_bp
from dashboard import dashboard_bp
from models import Docente, Carrera
from datetime import datetime

def create_app():
    app = Flask(__name__)
    
    # Configuración básica
    app.config['SECRET_KEY'] = 'clave-secreta'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializar extensiones
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # Registrar blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)

    # Ruta principal -> redirige al login
    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))

    # Crear tablas si no existen y poblar la tabla de carreras
    with app.app_context():
        db.create_all()

        if not Carrera.query.first():
            carreras = [
                {"nombre": "Licenciatura en Nutrición", "institucion": "Juchitan"},
                {"nombre": "Licenciatura en Enfermería", "institucion": "Juchitan"},
                {"nombre": "Lic. en Ciencias Empresariales", "institucion": "Ixtepec"},
                {"nombre": "Lic. en Derecho", "institucion": "Ixtepec"},
                {"nombre": "Ing. en Desarrollo de Software y Sistemas Inteligentes", "institucion": "Ixtepec"},
                {"nombre": "Ing. en Logística y Cadenas de suministros", "institucion": "Ixtepec"},
                {"nombre": "Lic. en Comercio Exterior y Gestión de Aduanas", "institucion": "Ixtepec"},
                {"nombre": "Lic. en Administración Pública", "institucion": "Ixtepec"},
                {"nombre": "Lic. en Informática", "institucion": "Ixtepec"},
                {"nombre": "Ingeniería Química", "institucion": "Tehuantepec"},
                {"nombre": "Ingeniería de Petróleos", "institucion": "Tehuantepec"},
                {"nombre": "Ingeniería en Diseño", "institucion": "Tehuantepec"},
                {"nombre": "Ingeniería en Computación", "institucion": "Tehuantepec"},
                {"nombre": "Ingeniería Industrial", "institucion": "Tehuantepec"},
                {"nombre": "Licenciatura en Matemáticas Aplicadas", "institucion": "Tehuantepec"},
                {"nombre": "Ingeniería en Energías Renovables", "institucion": "Tehuantepec"}
            ]
            for carrera_data in carreras:
                nueva_carrera = Carrera(nombre=carrera_data["nombre"], institucion=carrera_data["institucion"])
                db.session.add(nueva_carrera)
            db.session.commit()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)