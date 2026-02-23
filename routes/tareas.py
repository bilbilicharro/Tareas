from flask import Blueprint, render_template, redirect, url_for, request, session
from models import db  # Importación centralizada de db
from models.tareas import Tarea

tareas_bp = Blueprint('tareas', __name__)

@tareas_bp.route('/')
def list_tareas():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    tarea = Tarea.query.filter_by(user_id=session['user_id']).all()
    return render_template('tareas.html', tareas=tarea)

@tareas_bp.route('/add', methods=['POST'])
def add_tareas():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    title = request.form['title']
    new_tarea = Tarea(title=title, user_id=session['user_id'])
    db.session.add(new_tarea)
    db.session.commit()
    return redirect(url_for('tareas.list_tareas'))
