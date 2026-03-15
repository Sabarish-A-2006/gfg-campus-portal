import pymysql
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Global database engine
engine = None
SessionLocal = None

def init_db(app):
    """Initialize database with Flask app"""
    global engine, SessionLocal
    
    # Build the connection string
    user = app.config['MYSQL_USER']
    password = app.config['MYSQL_PASSWORD']
    host = app.config['MYSQL_HOST']
    port = app.config['MYSQL_PORT']
    database = app.config['MYSQL_DB']
    
    # Create SQLAlchemy engine with PyMySQL
    connection_string = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
    engine = create_engine(connection_string, echo=False)
    SessionLocal = sessionmaker(bind=engine)
    
    return engine

def get_db():
    """Get database connection"""
    global engine
    if engine:
        return engine.connect()
    return None

def create_tables(app):
    """Create all required tables"""
    try:
        # Build connection string
        user = app.config['MYSQL_USER']
        password = app.config['MYSQL_PASSWORD']
        host = app.config['MYSQL_HOST']
        port = app.config['MYSQL_PORT']
        database = app.config['MYSQL_DB']
        
        connection_string = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}"
        temp_engine = create_engine(connection_string)
        
        with temp_engine.begin() as conn:
            # Users table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    role ENUM('student', 'admin') DEFAULT 'student',
                    problems_solved INT DEFAULT 0,
                    points INT DEFAULT 0,
                    coding_streak INT DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            '''))
            
            # Events table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS events (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    title VARCHAR(150) NOT NULL,
                    description TEXT NOT NULL,
                    event_date DATETIME NOT NULL,
                    location VARCHAR(255),
                    created_by INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (created_by) REFERENCES users(id)
                )
            '''))
            
            # Announcements table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS announcements (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    title VARCHAR(150) NOT NULL,
                    message TEXT NOT NULL,
                    created_by INT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (created_by) REFERENCES users(id)
                )
            '''))
            
            # Event Registrations table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS event_registrations (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id INT NOT NULL,
                    event_id INT NOT NULL,
                    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE KEY unique_registration (user_id, event_id),
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
                )
            '''))
            
            # Progress table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS progress (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id INT NOT NULL,
                    topic VARCHAR(100) NOT NULL,
                    problems_solved INT DEFAULT 0,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    UNIQUE KEY unique_user_topic (user_id, topic),
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            '''))
            
            # Notifications table
            conn.execute(text('''
                CREATE TABLE IF NOT EXISTS notifications (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id INT NOT NULL,
                    title VARCHAR(150) NOT NULL,
                    message TEXT NOT NULL,
                    type ENUM('general', 'event', 'announcement') DEFAULT 'general',
                    is_read BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                )
            '''))
        
        print("✅ Database tables created successfully!")
        return True
    except Exception as e:
        print(f"⚠️ Database setup error: {e}")
        return False
