from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user_model import User
import re

auth_bp = Blueprint('auth', __name__)

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    # At least 6 characters
    return len(password) >= 6

@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    """Handle user signup"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not name or not email or not password or not confirm_password:
            flash('All fields are required', 'danger')
            return redirect(url_for('auth.signup'))
        
        if not validate_email(email):
            flash('Invalid email format', 'danger')
            return redirect(url_for('auth.signup'))
        
        if not validate_password(password):
            flash('Password must be at least 6 characters', 'danger')
            return redirect(url_for('auth.signup'))
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('auth.signup'))
        
        # Check if user already exists
        existing_user = User.get_user_by_email(email)
        if existing_user:
            flash('Email already registered', 'danger')
            return redirect(url_for('auth.signup'))
        
        # Create user
        if User.create_user(name, email, password):
            flash('Account created successfully! Please login.', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('Error creating account', 'danger')
            return redirect(url_for('auth.signup'))
    
    return render_template('signup.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash('Email and password are required', 'danger')
            return redirect(url_for('auth.login'))
        
        # Verify credentials
        user = User.verify_password(email, password)
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_role'] = user['role']
            session.permanent = True
            
            if user['role'] == 'admin':
                flash(f"Welcome {user['name']}!", 'success')
                return redirect(url_for('admin.dashboard'))
            else:
                flash(f"Welcome {user['name']}!", 'success')
                return redirect(url_for('student.dashboard'))
        else:
            flash('Invalid email or password', 'danger')
            return redirect(url_for('auth.login'))
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    """Handle user logout"""
    session.clear()
    flash('You have been logged out', 'success')
    return redirect(url_for('auth.login'))

@auth_bp.route('/')
def home():
    """Home page"""
    from models.user_model import User
    total_students = User.get_total_students()
    return render_template('home.html', total_students=total_students)
