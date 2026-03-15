import os
from flask import Flask, render_template, session
from datetime import timedelta
from config import config
from database.db_config import init_db, create_tables

app = Flask(__name__)

# Load configuration
env = os.getenv('FLASK_ENV', 'development')
app.config.from_object(config[env])

# Initialize database
init_db(app)

# Configure session
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

# Register blueprints
from routes.auth_routes import auth_bp
from routes.student_routes import student_bp
from routes.admin_routes import admin_bp

app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)

# Make models available to templates
@app.context_processor
def inject_globals():
    return {
        'session': session
    }

# Register custom Jinja2 filters
@app.template_filter('enumerate')
def jinja_enumerate(sequence):
    """Add enumerate filter to Jinja2"""
    return enumerate(sequence)

@app.before_request
def setup():
    """Initialize database tables on first request"""
    if not hasattr(app, '_db_initialized'):
        create_tables(app)
        app._db_initialized = True

@app.route('/')
def index():
    """Home page"""
    from models.user_model import User
    total_students = User.get_total_students()
    if 'user_id' in session:
        if session.get('user_role') == 'admin':
            return render_template('home.html', user=session, total_students=total_students)
        else:
            return render_template('home.html', user=session, total_students=total_students)
    return render_template('home.html', total_students=total_students)

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    print("\n" + "="*50)
    print("GFG Campus Club Portal Starting...")
    print("="*50)
    print("Database initialized")
    print("Routes loaded")
    print("Access at: http://localhost:5000")
    print("="*50 + "\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
