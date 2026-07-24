from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()


def create_app(test_config: dict | None = None):
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev'
    app.config.setdefault('SQLALCHEMY_DATABASE_URI', 'sqlite:///app.db')
    app.config.setdefault('SQLALCHEMY_TRACK_MODIFICATIONS', False)

    if test_config:
        app.config.update(test_config)


    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'

    # Return JSON 401 for API endpoints instead of redirecting
    @login_manager.unauthorized_handler
    def unauthorized():
        from flask import jsonify, request, redirect, url_for
        if request.path.startswith('/api/') or request.is_json:
            return jsonify({'error': 'login required'}), 401
        return redirect(url_for('main.login'))

    with app.app_context():
        # import models so they are registered with SQLAlchemy
        from . import models  # noqa: F401
        db.create_all()

        # configure user loader after models are available
        from .models import User
        @login_manager.user_loader
        def load_user(user_id):
                return db.session.get(User, int(user_id))

    from . import routes
    app.register_blueprint(routes.bp)

    return app
