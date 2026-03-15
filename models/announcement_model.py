import pymysql

class Announcement:
    """Announcement model for handling announcement database operations"""
    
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
    def create_announcement(title, message, created_by):
        """Create a new announcement"""
        try:
            conn = Announcement.create_connection()
            if not conn:
                return None
            
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO announcements (title, message, created_by) VALUES (%s, %s, %s)',
                (title, message, created_by)
            )
            conn.commit()
            announcement_id = cursor.lastrowid
            cursor.close()
            conn.close()
            return announcement_id
        except Exception as e:
            print(f"Error creating announcement: {e}")
            return None
    
    @staticmethod
    def get_announcement_by_id(announcement_id):
        """Get announcement by ID"""
        try:
            conn = Announcement.create_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT * FROM announcements WHERE id = %s', (announcement_id,))
            announcement = cursor.fetchone()
            cursor.close()
            conn.close()
            return announcement
        except Exception as e:
            print(f"Error fetching announcement: {e}")
            return None
    
    @staticmethod
    def get_all_announcements(limit=None):
        """Get all announcements ordered by date"""
        try:
            conn = Announcement.create_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            if limit:
                cursor.execute('SELECT a.*, u.name FROM announcements a JOIN users u ON a.created_by = u.id ORDER BY a.created_at DESC LIMIT %s', (limit,))
            else:
                cursor.execute('SELECT a.*, u.name FROM announcements a JOIN users u ON a.created_by = u.id ORDER BY a.created_at DESC')
            announcements = cursor.fetchall()
            cursor.close()
            conn.close()
            return announcements
        except Exception as e:
            print(f"Error fetching announcements: {e}")
            return []
    
    @staticmethod
    def update_announcement(announcement_id, title, message):
        """Update an announcement"""
        try:
            conn = Announcement.create_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE announcements SET title = %s, message = %s WHERE id = %s',
                (title, message, announcement_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating announcement: {e}")
            return False
    
    @staticmethod
    def delete_announcement(announcement_id):
        """Delete an announcement"""
        try:
            conn = Announcement.create_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute('DELETE FROM announcements WHERE id = %s', (announcement_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting announcement: {e}")
            return False
