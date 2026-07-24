from flask import Blueprint, render_template, jsonify, request, abort, redirect, url_for
from .models import Task, User
from . import db
from flask_login import login_user, logout_user, login_required, current_user

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/api/tasks', methods=['GET'])
def tasks():
    tasks = Task.query.all()
    return jsonify([t.to_dict() for t in tasks])


@bp.route('/api/tasks', methods=['POST'])
@login_required
def create_task():
    data = request.get_json() or {}
    title = data.get('title')
    if not title:
        return jsonify({'error': 'title is required'}), 400
    task = Task(title=title)
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201


@bp.route('/api/tasks/<int:task_id>', methods=['GET'])
def task_detail(task_id: int):
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict())


@bp.route('/api/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id: int):
    task = Task.query.get_or_404(task_id)
    data = request.get_json() or {}
    if 'title' in data:
        task.title = data['title']
    if 'completed' in data:
        task.completed = bool(data['completed'])
    db.session.commit()
    return jsonify(task.to_dict())


@bp.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id: int):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return ('', 204)


@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    data = request.get_json(silent=True) or {}
    # support form POST from HTML forms
    if not data and request.form:
        data = request.form.to_dict()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error': 'username and password required'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'username exists'}), 400
    u = User(username=username)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    return jsonify({'created': u.id}), 201


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    data = request.get_json(silent=True) or {}
    # support form POST from HTML forms
    if not data and request.form:
        data = request.form.to_dict()
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error': 'username and password required'}), 400
    u = User.query.filter_by(username=username).first()
    if not u or not u.check_password(password):
        return jsonify({'error': 'invalid credentials'}), 401
    login_user(u)
    return jsonify({'id': u.id, 'username': u.username})


@bp.route('/logout', methods=['POST'])
def logout():
    logout_user()
    return ('', 204)
