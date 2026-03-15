from flask import Blueprint, render_template, session, redirect, url_for, jsonify, request
from functools import wraps
from models.user_model import User
from models.event_model import Event
from models.announcement_model import Announcement
from models.notification_model import Notification

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator to check if user is admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'admin':
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/dashboard')
@login_required
def dashboard():
    """Student dashboard"""
    user_id = session['user_id']
    user = User.get_user_by_id(user_id)
    leaderboard = User.get_leaderboard(5)
    announcements = Announcement.get_all_announcements(3)
    upcoming_events = Event.get_all_events(5)
    
    return render_template('student_dashboard.html', 
                         user=user, 
                         leaderboard=leaderboard,
                         announcements=announcements,
                         upcoming_events=upcoming_events)

@student_bp.route('/leaderboard')
@login_required
def leaderboard():
    """View leaderboard"""
    leaderboard = User.get_leaderboard(100)
    total_students = User.get_total_students()
    return render_template('leaderboard.html', leaderboard=leaderboard, total_students=total_students)

@student_bp.route('/events')
@login_required
def events():
    """View events"""
    user_id = session['user_id']
    all_events = Event.get_all_events()
    
    # Check registration status for each event
    for event in all_events:
        event['is_registered'] = Event.is_user_registered(user_id, event['id'])
        event['registered_count'] = Event.get_registered_count(event['id'])
    
    return render_template('events.html', events=all_events)

@student_bp.route('/register/<int:event_id>', methods=['POST'])
@login_required
def register_event(event_id):
    """Register for an event"""
    user_id = session['user_id']
    if Event.register_user(user_id, event_id):
        return {'status': 'success', 'message': 'Registered successfully'}
    return {'status': 'error', 'message': 'Error registering for event'}, 400

@student_bp.route('/unregister/<int:event_id>', methods=['POST'])
@login_required
def unregister_event(event_id):
    """Unregister from an event"""
    user_id = session['user_id']
    if Event.unregister_user(user_id, event_id):
        return {'status': 'success', 'message': 'Unregistered successfully'}
    return {'status': 'error', 'message': 'Error unregistering from event'}, 400

@student_bp.route('/profile')
@login_required
def profile():
    """View user profile"""
    user_id = session['user_id']
    user = User.get_user_by_id(user_id)
    return render_template('profile.html', user=user)

@student_bp.route('/resources')
@login_required
def resources():
    """View coding resources"""
    resources = [
        {
            'title': 'Data Structures',
            'description': 'Learn fundamental data structures',
            'link': 'https://www.geeksforgeeks.org/data-structures/',
            'icon': '📚'
        },
        {
            'title': 'Algorithms',
            'description': 'Master algorithm concepts',
            'link': 'https://www.geeksforgeeks.org/fundamentals-of-algorithms/',
            'icon': '⚙️'
        },
        {
            'title': 'Interview Preparation',
            'description': 'Prepare for technical interviews',
            'link': 'https://www.geeksforgeeks.org/interview-preparation-for-software-developer/',
            'icon': '💼'
        },
        {
            'title': 'Coding Sheets',
            'description': 'DSA coding sheet for placement',
            'link': 'https://www.geeksforgeeks.org/dsa-sheet-for-placement-preparation/',
            'icon': '📋'
        }
    ]
    return render_template('resources.html', resources=resources)

@student_bp.route('/notifications')
@login_required
def get_notifications():
    """Get user notifications as JSON"""
    user_id = session['user_id']
    notifications = Notification.get_user_notifications(user_id)
    unread_count = Notification.get_unread_count(user_id)
    
    return jsonify({
        'notifications': notifications,
        'unread_count': unread_count
    })

@student_bp.route('/notifications/<int:notification_id>/read', methods=['POST'])
@login_required
def mark_notification_read(notification_id):
    """Mark a notification as read"""
    user_id = session['user_id']
    if Notification.mark_as_read(notification_id, user_id):
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error'}), 400
