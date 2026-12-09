import os
from flask import Flask, app
from flask_login import LoginManager, current_user
from . import auth


def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # initialize login manager
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    # import and register blueprints
    from .routes import main_bp
    from . import auth   # import the module (not just blueprint)
    app.register_blueprint(main_bp)
    app.register_blueprint(auth.auth_bp)

    # register the user loader function from auth module
    login_manager.user_loader(auth.load_user)

    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    return app
