from flask import request, jsonify
from app import db, bcrypt
from app.models import User
from . import auth_bp
import jwt
import datetime
import os

# --- 1. User Registration API ---
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    # Basic Validation
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing email or password'}), 400

    # Check if user already exists
    if User.query.filter_by(email=data.get('email')).first():
        return jsonify({'message': 'User already exists'}), 409

    # Hash the password (Security Requirement)
    hashed_password = bcrypt.generate_password_hash(data.get('password')).decode('utf-8')

    # Create new user
    # Note: 'role' defaults to 'user' automatically via the Model
    new_user = User(
        email=data.get('email'),
        password_hash=hashed_password,
        role=data.get('role', 'user') # Allow setting admin for testing, strictly strictly strictly defaults to 'user' usually
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({'message': 'User registered successfully'}), 201

# --- 2. User Login API ---
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing credentials'}), 400

    # Find user by email
    user = User.query.filter_by(email=data.get('email')).first()

    # Verify User and Password
    if user and bcrypt.check_password_hash(user.password_hash, data.get('password')):
        
        # Generate JWT Token (Security Requirement)
        # Payload includes user_id, role, and expiration time
        token_payload = {
            'user_id': user.id,
            'role': user.role,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24) # Token valid for 24 hours
        }
        
        # Encode token using the Secret Key from Config
        # Note: We access current_app to get config securely
        from flask import current_app
        token = jwt.encode(token_payload, current_app.config['JWT_SECRET_KEY'], algorithm="HS256")

        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {
                'id': user.id,
                'email': user.email,
                'role': user.role
            }
        }), 200

    return jsonify({'message': 'Invalid credentials'}), 401