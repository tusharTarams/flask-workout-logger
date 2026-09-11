import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()


def create_app():
    # 1. Dynamically target the absolute path to your inner project directory
    inner_project_dir = os.path.dirname(os.path.abspath(__file__))
    instance_path = os.path.join(inner_project_dir, 'instance')
    
    # 2. FORCE Python to physically build the directory before anything else runs!
    os.makedirs(instance_path, exist_ok=True)
    
    app = Flask(__name__, instance_path=instance_path)

    app.config["SECRET_KEY"] = "secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite"

    # 3. Connect Flask to SQLAlchemy
    db.init_app(app)
    
    # 4. Generate the database file safely inside the newly built directory
    with app.app_context():
        db.create_all()

    # flask login setup
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # 5. Blueprints
    from .main import main as main_blueprint
    app.register_blueprint(main_blueprint)

    from .auth import auth as auth_blueprint
    app.register_blueprint(auth_blueprint)

    return app
