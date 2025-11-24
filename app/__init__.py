# app/__init__.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from .config import Config

# Initialize extensions
db = SQLAlchemy()
bcrypt = Bcrypt()

def create_app(config_class=Config):
    """
    Application Factory Function.
    Creates and configures the Flask application.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions with the app
    CORS(app)
    db.init_app(app)
    bcrypt.init_app(app)

    # --- Register Blueprints (API Modules) ---
    # Register the Authentication module
    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/v1/auth') 
    
    # Register the Entity (Tasks) module
    from app.entity import entity_bp
    app.register_blueprint(entity_bp, url_prefix='/api/v1/tasks')
    
    return app