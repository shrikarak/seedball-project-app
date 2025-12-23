from flask import Flask
from flask_login import LoginManager
import json
import os

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'a-very-secret-key'
    app.config['UPLOAD_FOLDER'] = 'static/uploads'

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.get(user_id)

    from .auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from .routes import routes_bp
    app.register_blueprint(routes_bp)

    return app
