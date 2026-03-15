from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify, flash
from functools import wraps
from models.event_model import Event
from models.announcement_model import Announcement
from models.user_model import User
from datetime import datetime

def admin_required(f):
    """Decorator to check if user is admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session or session.get('user_role') != 'admin':
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    """Admin dashboard"""
    all_events = Event.get_all_events()
    announcements = Announcement.get_all_announcements()
    total_students = User.get_total_students()
    leaderboard = User.get_leaderboard(10)

    # Ensure event_date is a datetime for comparisons and templates
    def to_datetime(value):
        if isinstance(value, str):
            for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
                try:
                    return datetime.strptime(value, fmt)
                except ValueError:
                    continue
        return value

    for event in all_events:
        if 'event_date' in event:
            event['event_date'] = to_datetime(event['event_date'])

    # Get upcoming events (next 5)
    now = datetime.now()
    upcoming_events = [event for event in all_events if isinstance(event.get('event_date'), datetime) and event['event_date'] >= now]
    upcoming_events = upcoming_events[:5]

    # Events this month
    start_of_month = datetime(now.year, now.month, 1)
    events_this_month = sum(
        1
        for event in all_events
        if isinstance(event.get('event_date'), datetime) and event['event_date'] >= start_of_month
    )

    # Get recent events (last 5 created)
    recent_events = all_events[-5:] if len(all_events) > 5 else all_events

    return render_template('admin_dashboard.html', 
                         events=all_events,
                         announcements=announcements,
                         total_students=total_students,
                         leaderboard=leaderboard,
                         upcoming_events=upcoming_events,
                         recent_events=recent_events,
                         events_this_month=events_this_month)

@admin_bp.route('/create-event', methods=['GET', 'POST'])
@admin_required
def create_event():
    """Create a new event"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        event_date = request.form.get('event_date')
        location = request.form.get('location')
        
        if not all([title, description, event_date, location]):
            flash('All fields are required', 'danger')
            return redirect(url_for('admin.create_event'))
        
        try:
            event_id = Event.create_event(title, description, event_date, location, session['user_id'])
            if event_id:
                flash('Event created successfully', 'success')
                return redirect(url_for('admin.dashboard'))
        except Exception as e:
            flash(f'Error creating event: {str(e)}', 'danger')
        
        return redirect(url_for('admin.create_event'))
    
    return render_template('create_event.html')

@admin_bp.route('/edit-event/<int:event_id>', methods=['GET', 'POST'])
@admin_required
def edit_event(event_id):
    """Edit an event"""
    event = Event.get_event_by_id(event_id)
    
    if not event:
        flash('Event not found', 'danger')
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        event_date = request.form.get('event_date')
        location = request.form.get('location')
        
        if not all([title, description, event_date, location]):
            flash('All fields are required', 'danger')
            return redirect(url_for('admin.edit_event', event_id=event_id))
        
        if Event.update_event(event_id, title, description, event_date, location):
            flash('Event updated successfully', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Error updating event', 'danger')
    
    return render_template('edit_event.html', event=event)

@admin_bp.route('/delete-event/<int:event_id>', methods=['POST'])
@admin_required
def delete_event(event_id):
    """Delete an event"""
    if Event.delete_event(event_id):
        flash('Event deleted successfully', 'success')
    else:
        flash('Error deleting event', 'danger')
    
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/post-announcement', methods=['GET', 'POST'])
@admin_required
def post_announcement():
    """Post an announcement"""
    if request.method == 'POST':
        title = request.form.get('title')
        message = request.form.get('message')
        
        if not title or not message:
            flash('Title and message are required', 'danger')
            return redirect(url_for('admin.post_announcement'))
        
        if Announcement.create_announcement(title, message, session['user_id']):
            flash('Announcement posted successfully', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Error posting announcement', 'danger')
    
    return render_template('post_announcement.html')

@admin_bp.route('/event-registrations/<int:event_id>')
@admin_required
def event_registrations(event_id):
    """View registered students for an event"""
    event = Event.get_event_by_id(event_id)
    
    if not event:
        flash('Event not found', 'danger')
        return redirect(url_for('admin.dashboard'))
    
    registered_users = Event.get_registered_users(event_id)
    return render_template('event_registrations.html', event=event, registered_users=registered_users)

@admin_bp.route('/leaderboard')
@admin_required
def leaderboard():
    """View leaderboard"""
    leaderboard = User.get_leaderboard(100)
    return render_template('leaderboard.html', leaderboard=leaderboard)

@admin_bp.route('/manage-users')
@admin_required
def manage_users():
    """Manage users"""
    students = User.get_users_by_role('student')
    admins = User.get_users_by_role('admin')
    return render_template('manage_users.html', students=students, admins=admins)
