from app import create_app, db
import os

# Create the application instance
app = create_app()

if __name__ == '__main__':
    # Create the application context
    with app.app_context():
        # This ensures the tables exist in the DB
        # Since we created them manually in MySQL, this just verifies the connection
        db.create_all()
        
    # Run the server in debug mode (allows auto-reload when you change code)
    # Note: In production (Scalability Note), you would use Gunicorn, not app.run
    app.run(debug=True)