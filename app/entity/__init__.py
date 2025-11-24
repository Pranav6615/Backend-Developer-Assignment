from flask import Blueprint

# Define the Blueprint named 'entity' (for tasks)
entity_bp = Blueprint('entity', __name__)

from . import routes