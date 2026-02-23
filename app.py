from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap import Bootstrap
from flask import session
from models import db

# Inicialización de la aplicación y configuración

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'mysecret'
Bootstrap(app)
db.init_app(app)

# Importación de modelos desde la carpeta models
from models.user import User
from models.tareas import Tarea

# Importación de Blueprints desde la carpeta routes
from routes.auth import auth_bp
from routes.tareas import tareas_bp

# Registro de Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(tareas_bp, url_prefix='/tareas')

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return redirect(url_for('tareas.list_tareas'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
