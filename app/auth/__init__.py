
from flask import Blueprint

# Define the Blueprint named 'auth'
auth_bp = Blueprint('auth', __name__)

# Import the routes so they are registered with the blueprint
from . import routes