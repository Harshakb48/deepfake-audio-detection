import os
from flask import Flask, flash, redirect, url_for
from flask_login import LoginManager, current_user


def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
    app.config['MAX_CONTENT_LENGTH'] = 25 * 1024 * 1024  # 25 MB upload limit
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    from .routes import main_bp
    from . import auth
    app.register_blueprint(main_bp)
    app.register_blueprint(auth.auth_bp)
    login_manager.user_loader(auth.load_user)

    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    @app.errorhandler(413)
    def too_large(_e):
        flash('File too large (max 25 MB).', 'danger')
        return redirect(url_for('main.dashboard'))

    return app
