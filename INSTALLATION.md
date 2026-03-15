# Installation & Quick Start Guide

## Prerequisites

Before starting, ensure you have:

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- Git (optional)
- A code editor (VS Code, PyCharm, etc.)

## Windows Installation

### Step 1: Download and Install Prerequisites

1. **Python**: Download from https://www.python.org/downloads/
   - Check "Add Python to PATH" during installation

2. **MySQL Server**: Download from https://dev.mysql.com/downloads/mysql/
   - During installation, remember your root password

3. **MySQL Workbench** (optional): For easier database management

### Step 2: Navigate to Project Directory

```bash
cd c:\Users\Srinivasan\geeksforgeeks\gfg-campus-portal
```

### Step 3: Run Setup Script

Double-click `setup.bat` or run:

```bash
setup.bat
```

This will automatically:

- Create a virtual environment
- Install all dependencies
- Display next steps

### Step 4: Create MySQL Database

Open Command Prompt or MySQL Workbench:

```bash
mysql -u root -p
```

Enter your MySQL password, then:

```sql
CREATE DATABASE gfg_portal;
EXIT;
```

### Step 5: Configure Database Connection

**Option A: Using .env file (Recommended)**

1. Copy `.env.example` to `.env`
2. Edit `.env` with your MySQL credentials:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=gfg_portal
```

**Option B: Edit config.py directly**
Update the database credentials in `config.py`

### Step 6: Start the Application

```bash
# Activate virtual environment (if not already activated)
venv\Scripts\activate

# Run the app
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 7: Access the Application

Open browser and go to: **http://localhost:5000**

---

## Linux/macOS Installation

### Step 1: Install Prerequisites

**Ubuntu/Debian:**

```bash
sudo apt-get update
sudo apt-get install python3 python3-venv mysql-server
```

**macOS (using Homebrew):**

```bash
brew install python3 mysql
```

### Step 2: Navigate to Project

```bash
cd ~/gfg-campus-portal
```

### Step 3: Run Setup Script

```bash
chmod +x setup.sh
./setup.sh
```

### Step 4: Create MySQL Database

```bash
mysql -u root -p
```

Then run:

```sql
CREATE DATABASE gfg_portal;
EXIT;
```

### Step 5: Configure Database

Copy and edit `.env` file:

```bash
cp .env.example .env
nano .env  # or use your preferred editor
```

Update with your MySQL credentials

### Step 6: Start Application

```bash
# Activate virtual environment
source venv/bin/activate

# Run the app
python3 app.py
```

### Step 7: Access Application

Open browser: **http://localhost:5000**

---

## Docker Installation (Optional)

If you prefer Docker:

```dockerfile
# Create Dockerfile in project root
FROM python:3.9

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

Build and run:

```bash
docker build -t gfg-portal .
docker run -p 5000:5000 \
  -e MYSQL_HOST=host.docker.internal \
  -e MYSQL_USER=root \
  -e MYSQL_PASSWORD=password \
  gfg-portal
```

---

## Troubleshooting

### Issue: "Python not found"

**Solution**:

- Ensure Python is installed and added to PATH
- Restart terminal after installing Python
- Use `python3` instead of `python` on Linux/macOS

### Issue: "MySQL connection error"

**Solution**:

1. Ensure MySQL server is running
2. Check credentials in `.env` or `config.py`
3. Verify database exists: `SHOW DATABASES;`
4. Check user permissions: `GRANT ALL PRIVILEGES ON gfg_portal.* TO 'root'@'localhost';`

### Issue: "Port 5000 already in use"

**Solution**:

```bash
# Windows: Find and kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS:
lsof -ti:5000 | xargs kill -9
```

Or change port in `app.py`:

```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)
```

### Issue: "ModuleNotFoundError"

**Solution**:

- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again
- Check Python version: `python --version`

---

## First-Time Setup

### Create Admin Account

1. Sign up at http://localhost:5000/signup
2. Use your email and password
3. Open MySQL:

```bash
mysql -u root -p gfg_portal
UPDATE users SET role='admin' WHERE email='your-email@example.com';
```

### Test the Application

1. **Student features**: Create student account
2. **Admin features**: Use admin account
3. **Create event**: Post an event
4. **Register for event**: Register as student
5. **View leaderboard**: Check rankings

---

## Development Commands

```bash
# Activate virtual environment
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Install new package
pip install package-name

# Freeze dependencies
pip freeze > requirements.txt

# Run database setup
python app.py

# Run tests (if added)
pytest

# Deactivate virtual environment
deactivate
```

---

## Production Deployment

### Using Gunicorn

```bash
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Using Nginx

```nginx
# /etc/nginx/sites-available/gfg-portal
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
    }
}
```

### SSL/TLS with Let's Encrypt

```bash
sudo certbot certonly --standalone -d your-domain.com
```

---

## Database Backup

### Regular Backups

```bash
# Backup
mysqldump -u root -p gfg_portal > backup.sql

# Restore
mysql -u root -p gfg_portal < backup.sql
```

---

## Next Steps

1. ✅ Application installed
2. 📚 Read [README.md](README.md) for features
3. 🔐 Create admin account
4. 🎨 Customize styling in `static/css/style.css`
5. 📝 Modify templates in `templates/`
6. 🚀 Deploy to production

---

## Support & Resources

- **Documentation**: See README.md
- **Issues**: Check troubleshooting section
- **Code**: Review routes/, models/, templates/
- **Database**: Use MySQL Workbench for visualization

---

**Happy Coding!** 🚀
