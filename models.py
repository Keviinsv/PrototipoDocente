from extensions import db
from flask_login import UserMixin
from datetime import datetime

class Docente(UserMixin, db.Model):
    __tablename__ = "docentes"
    id = db.Column(db.Integer, primary_key=True)
    numero_nomina = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(120), nullable=False)
    carrera_id = db.Column(db.Integer, db.ForeignKey("carreras.id"), nullable=False)
    institucion = db.Column(db.String(50), nullable=False)
    materia_impartida = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    cursos = db.relationship("Curso", backref="docente", lazy=True)

class Carrera(db.Model):
    __tablename__ = "carreras"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), unique=False, nullable=False)
    institucion = db.Column(db.String(50), nullable=False)
    docentes = db.relationship("Docente", backref="carrera", lazy=True)

class Materia(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    descripcion = db.Column(db.String(250))

    cursos = db.relationship("Curso", backref="materia", lazy=True)

class Alumno(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    cursos = db.relationship("Curso", secondary="curso_alumno", back_populates="alumnos")
    reportes = db.relationship("Reporte", backref="alumno", lazy=True)

curso_alumno = db.Table("curso_alumno",
    db.Column("curso_id", db.Integer, db.ForeignKey("curso.id")),
    db.Column("alumno_id", db.Integer, db.ForeignKey("alumno.id"))
)

class Curso(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    docente_id = db.Column(db.Integer, db.ForeignKey("docentes.id"), nullable=False)
    materia_id = db.Column(db.Integer, db.ForeignKey("materia.id"), nullable=False)

    alumnos = db.relationship("Alumno", secondary=curso_alumno, back_populates="cursos")

class Reporte(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String(250))
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    alumno_id = db.Column(db.Integer, db.ForeignKey("alumno.id"), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey("curso.id"), nullable=False)