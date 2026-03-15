import pymysql
import bcrypt

class User:
    """User model for handling user database operations"""
    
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
    def create_user(name, email, password, role='student'):
        """Create a new user with hashed password"""
        try:
            conn = User.create_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            
            cursor.execute(
                'INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)',
                (name, email, hashed_password, role)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error creating user: {e}")
            return False
    
    @staticmethod
    def get_user_by_email(email):
        """Get user by email"""
        try:
            conn = User.create_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT * FROM users WHERE email = %s', (email,))
            user = cursor.fetchone()
            cursor.close()
            conn.close()
            return user
        except Exception as e:
            print(f"Error fetching user: {e}")
            return None
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        try:
            conn = User.create_connection()
            if not conn:
                return None
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))
            user = cursor.fetchone()
            cursor.close()
            conn.close()
            return user
        except Exception as e:
            print(f"Error fetching user: {e}")
            return None
    
    @staticmethod
    def verify_password(email, password):
        """Verify user password"""
        user = User.get_user_by_email(email)
        if user:
            try:
                if bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                    return user
            except Exception as e:
                print(f"Password verification error: {e}")
        return None
    
    @staticmethod
    def get_leaderboard(limit=10):
        """Get top students by points"""
        try:
            conn = User.create_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute(
                'SELECT id, name, problems_solved, points, coding_streak FROM users WHERE role = %s ORDER BY points DESC LIMIT %s',
                ('student', limit)
            )
            users = cursor.fetchall()
            cursor.close()
            conn.close()
            return users
        except Exception as e:
            print(f"Error fetching leaderboard: {e}")
            return []
    
    @staticmethod
    def increment_problems_solved(user_id, points=10):
        """Increment problems solved and update points"""
        try:
            conn = User.create_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE users SET problems_solved = problems_solved + 1, points = points + %s WHERE id = %s',
                (points, user_id)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating user: {e}")
            return False
    
    @staticmethod
    def update_coding_streak(user_id):
        """Update coding streak"""
        try:
            conn = User.create_connection()
            if not conn:
                return False
            
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE users SET coding_streak = coding_streak + 1 WHERE id = %s',
                (user_id,)
            )
            conn.commit()
            cursor.close()
            conn.close()
            return True
        except Exception as e:
            print(f"Error updating streak: {e}")
            return False
    
    @staticmethod
    def get_total_users():
        """Get total number of users"""
        try:
            conn = User.create_connection()
            if not conn:
                return 0
            
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as total FROM users')
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return result[0] if result else 0
        except Exception as e:
            print(f"Error fetching total users: {e}")
            return 0
    
    @staticmethod
    def get_total_students():
        """Get total number of students (excluding admins)"""
        try:
            conn = User.create_connection()
            if not conn:
                return 0
            
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) as total FROM users WHERE role = %s', ('student',))
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return result[0] if result else 0
        except Exception as e:
            print(f"Error fetching total students: {e}")
            return 0
    
    @staticmethod
    def get_users_by_role(role='student'):
        """Get users by role"""
        try:
            conn = User.create_connection()
            if not conn:
                return []
            
            cursor = conn.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT id, name, email, problems_solved, points, coding_streak, created_at FROM users WHERE role = %s ORDER BY created_at DESC', (role,))
            users = cursor.fetchall()
            cursor.close()
            conn.close()
            return users
        except Exception as e:
            print(f"Error fetching users by role: {e}")
            return []
