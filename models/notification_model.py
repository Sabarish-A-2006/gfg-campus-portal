import pymysql
from datetime import datetime

class Notification:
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
            print(f"Database connection error: {e}")
            return None
    @staticmethod
    def create_notification(user_id, title, message, notification_type='general'):
        """Create a new notification"""
        try:
            conn = Notification.create_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO notifications (user_id, title, message, type, created_at, is_read)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (user_id, title, message, notification_type, datetime.now(), False))

            conn.commit()
            notification_id = cursor.lastrowid
            return notification_id

        except pymysql.Error as err:
            print(f"Error creating notification: {err}")
            return None
        finally:
            if conn:
                conn.close()

    @staticmethod
    def get_user_notifications(user_id, limit=10):
        """Get notifications for a user"""
        try:
            conn = Notification.create_connection()
            cursor = conn.cursor(pymysql.cursors.DictCursor)

            cursor.execute("""
                SELECT id, title, message, type, created_at, is_read
                FROM notifications
                WHERE user_id = %s
                ORDER BY created_at DESC
                LIMIT %s
            """, (user_id, limit))

            notifications = cursor.fetchall()

            # Format timestamps
            for notification in notifications:
                notification['created_at'] = notification['created_at'].strftime('%Y-%m-%d %H:%M:%S')

            return notifications

        except pymysql.Error as err:
            print(f"Error getting notifications: {err}")
            return []
        finally:
            if conn:
                conn.close()

    @staticmethod
    def mark_as_read(notification_id, user_id):
        """Mark a notification as read"""
        try:
            conn = Notification.create_connection()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE notifications
                SET is_read = TRUE
                WHERE id = %s AND user_id = %s
            """, (notification_id, user_id))

            conn.commit()
            return cursor.rowcount > 0

        except pymysql.Error as err:
            print(f"Error marking notification as read: {err}")
            return False
        finally:
            if conn:
                conn.close()

    @staticmethod
    def get_unread_count(user_id):
        """Get count of unread notifications"""
        try:
            conn = Notification.create_connection()
            cursor = conn.cursor()

            cursor.execute("""
                SELECT COUNT(*) as count
                FROM notifications
                WHERE user_id = %s AND is_read = FALSE
            """, (user_id,))

            result = cursor.fetchone()
            return result[0] if result else 0

        except pymysql.Error as err:
            print(f"Error getting unread count: {err}")
            return 0
        finally:
            if conn:
                conn.close()

    @staticmethod
    def create_event_notification(event_id, title, message):
        """Create notification for all users about an event"""
        try:
            conn = Notification.create_connection()
            cursor = conn.cursor()

            # Get all user IDs
            cursor.execute("SELECT id FROM users")
            users = cursor.fetchall()

            # Create notification for each user
            for user in users:
                cursor.execute("""
                    INSERT INTO notifications (user_id, title, message, type, created_at, is_read)
                    VALUES (%s, %s, %s, 'event', %s, %s)
                """, (user[0], title, message, datetime.now(), False))

            conn.commit()
            return True

        except pymysql.Error as err:
            print(f"Error creating event notifications: {err}")
            return False
        finally:
            if conn:
                conn.close()