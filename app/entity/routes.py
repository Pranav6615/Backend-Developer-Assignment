from flask import request, jsonify, current_app
from app import db
from app.models import Task, User
from . import entity_bp
import jwt
from functools import wraps

# --- Helper: JWT Decorator ---
# This protects routes so only logged-in users can access them
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Check Authorization header: "Bearer <token>"
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer '):
                token = auth_header.split(" ")[1]
        
        if not token:
            return jsonify({'message': 'Token is missing!'}), 401

        try:
            # Decode the token
            data = jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=["HS256"])
            # Find the user attached to this token
            current_user = User.query.get(data['user_id'])
            if not current_user:
                raise Exception("User not found")
        except Exception as e:
            return jsonify({'message': 'Token is invalid!'}), 401

        # Pass the current_user to the route
        return f(current_user, *args, **kwargs)

    return decorated

# --- 1. CREATE Task (POST) ---
@entity_bp.route('/', methods=['POST'])
@token_required
def create_task(current_user):
    data = request.get_json()
    
    if not data.get('title'):
        return jsonify({'message': 'Title is required'}), 400

    new_task = Task(
        title=data.get('title'),
        description=data.get('description', ''),
        user_id=current_user.id # Link task to the logged-in user
    )
    
    db.session.add(new_task)
    db.session.commit()
    
    return jsonify({'message': 'Task created!', 'task_id': new_task.id}), 201

# --- 2. READ Tasks (GET) ---
@entity_bp.route('/', methods=['GET'])
@token_required
def get_tasks(current_user):
    # ADMIN LOGIC: If admin, query ALL tasks. If user, query ONLY their tasks.
    if current_user.role == 'admin':
        tasks = Task.query.all()
    else:
        tasks = Task.query.filter_by(user_id=current_user.id).all()
    
    output = []
    for task in tasks:
        task_data = {
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'status': task.status,
            'created_at': task.created_at,
            # Add the owner's email so the Admin knows who created it
            'owner': task.user.email 
        }
        output.append(task_data)
        
    return jsonify({'tasks': output, 'role': current_user.role}), 200

# --- 3. UPDATE Task (PUT) ---
@entity_bp.route('/<int:id>', methods=['PUT'])
@token_required
def update_task(current_user, id):
    data = request.get_json()
    task = Task.query.get_or_404(id)

    # Security Check: Ensure user owns this task
    if task.user_id != current_user.id:
        return jsonify({'message': 'Permission denied'}), 403

    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.status = data.get('status', task.status)

    db.session.commit()
    return jsonify({'message': 'Task updated'}), 200

# --- 4. DELETE Task (DELETE) ---
@entity_bp.route('/<int:id>', methods=['DELETE'])
@token_required
def delete_task(current_user, id):
    task = Task.query.get_or_404(id)

    # Security Check: Ensure user owns this task (OR is Admin)
    if task.user_id != current_user.id and current_user.role != 'admin':
        return jsonify({'message': 'Permission denied'}), 403

    db.session.delete(task)
    db.session.commit()
    return jsonify({'message': 'Task deleted'}), 200