from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    # Matching the SQL schema defined in Step 3
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(100), nullable=False) # For secure password handling 
    
    # Role-based access control (RBAC) [cite: 12]
    role = db.Column(db.Enum('user', 'admin'), default='user', nullable=False)
    
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship: One User has Many Tasks
    # 'backref' creates a virtual column 'user' on the Task model
    tasks = db.relationship('Task', backref='user', lazy=True)

    def __repr__(self):
        return f"<User {self.email}>"

class Task(db.Model):
    __tablename__ = 'tasks'

    # Secondary entity for CRUD operations 
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.Enum('pending', 'in-progress', 'completed'), default='pending', nullable=False)
    
    # Foreign Key linking to the User table
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Task {self.title}>"