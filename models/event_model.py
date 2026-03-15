import pymysql

class Event:
    """Event model for handling event database operations"""

    @staticmethod
    def create_connection():
        """Create database connection"""
        try:
            from app import app
            conn = pymysql.connect(
                host=app.config['MYSQL_HOST'],
                user=app.config['MYSQL_USER'],
                password=app.config['MYSQL_PASSWORD'],
                database=app.config['MYSQL_DB'],
                port=app.config['MYSQL_PORT']
            )
            return conn
        except Exception as e:
            print(f"Connection error: {e}")
            return None

    @staticmethod
    def create_event(title, description, event_date, location, created_by):
        """Create a new event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return None

            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO events (title, description, event_date, location, created_by) VALUES (%s, %s, %s, %s, %s)',
                (title, description, event_date, location, created_by)
            )
            conn.commit()
            event_id = cursor.lastrowid
            cursor.close()
            conn.close()
            return event_id
        except Exception as e:
            print(f"Error creating event: {e}")
            return None

    @staticmethod
    def get_event_by_id(event_id):
        """Get event by ID"""
        try:
            conn = Event.create_connection()
            if not conn:
                return None

            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT * FROM events WHERE id = %s', (event_id,))
            event = cursor.fetchone()
            cursor.close()
            conn.close()
            return event
        except Exception as e:
            print(f"Error fetching event: {e}")
            return None

    @staticmethod
    def get_all_events(limit=None):
        """Get all events ordered by date"""
        try:
            conn = Event.create_connection()
            if not conn:
                return []

            cursor = conn.cursor(pymysql.cursors.DictCursor)
            if limit:
                cursor.execute('SELECT * FROM events ORDER BY event_date ASC LIMIT %s', (limit,))
            else:
                cursor.execute('SELECT * FROM events ORDER BY event_date ASC')
            events = cursor.fetchall()
            cursor.close()
            conn.close()
            return events
        except Exception as e:
            print(f"Error fetching events: {e}")
            return []

    @staticmethod
    def update_event(event_id, title, description, event_date, location):
        """Update an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return False

            cursor = conn.cursor()
            cursor.execute(
                'UPDATE events SET title = %s, description = %s, event_date = %s, location = %s WHERE id = %s',
                (title, description, event_date, location, event_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating event: {e}")
            return False

    @staticmethod
    def delete_event(event_id):
        """Delete an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return False

            cursor = conn.cursor()
            cursor.execute('DELETE FROM events WHERE id = %s', (event_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting event: {e}")
            return False

    @staticmethod
    def register_user(user_id, event_id):
        """Register user for an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return False

            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO event_registrations (user_id, event_id) VALUES (%s, %s)',
                (user_id, event_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error registering for event: {e}")
            return False

    @staticmethod
    def unregister_user(user_id, event_id):
        """Unregister user from an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return False

            cursor = conn.cursor()
            cursor.execute(
                'DELETE FROM event_registrations WHERE user_id = %s AND event_id = %s',
                (user_id, event_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error unregistering from event: {e}")
            return False

    @staticmethod
    def get_registered_count(event_id):
        """Get count of registered users for an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return 0

            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as count FROM event_registrations WHERE event_id = %s', (event_id,))
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return result[0] if result else 0
        except Exception as e:
            print(f"Error fetching registration count: {e}")
            return 0

    @staticmethod
    def is_user_registered(user_id, event_id):
        """Check if user is registered for an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return False

            cursor = conn.cursor()
            cursor.execute(
                'SELECT * FROM event_registrations WHERE user_id = %s AND event_id = %s',
                (user_id, event_id)
            )
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return result is not None
        except Exception as e:
            print(f"Error checking registration: {e}")
            return False

    @staticmethod
    def get_registered_users(event_id):
        """Get all users registered for an event"""
        try:
            conn = Event.create_connection()
            if not conn:
                return []

            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('''
                SELECT u.id, u.name, u.email, u.problems_solved, u.points, er.registered_at
                FROM users u
                JOIN event_registrations er ON u.id = er.user_id
                WHERE er.event_id = %s
                ORDER BY er.registered_at DESC
            ''', (event_id,))
            users = cursor.fetchall()
            cursor.close()
            conn.close()
            return users
        except Exception as e:
            print(f"Error fetching registered users: {e}")
            return []
