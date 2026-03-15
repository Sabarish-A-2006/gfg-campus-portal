# GeeksforGeeks Campus Club Portal

A modern, responsive full-stack web application for managing coding club activities, events, and student progress tracking.

## Features

### 🎓 Student Features

- User authentication (signup/login)
- Personal dashboard with stats
- Problem tracking and progress monitoring
- Coding streak counter
- Join coding events
- View campus leaderboard
- Access learning resources
- Real-time announcements

### 👨‍💼 Admin Features

- Manage events (create, edit, delete)
- Post announcements
- View student registrations
- Monitor student statistics
- Admin dashboard with analytics

### 🎨 UI/UX

- Dark coding theme with green/blue accents
- Fully responsive design
- Sidebar navigation
- Card-based layout
- Smooth animations and transitions
- Toast notifications

## Tech Stack

### Frontend

- **HTML5** - Markup
- **Tailwind CSS** - Styling
- **JavaScript** - Interactivity
- **Chart.js** - Data visualization

### Backend

- **Python Flask** - Web framework
- **Flask-MySQLdb** - MySQL integration
- **Bcrypt** - Password hashing
- **Python-dotenv** - Environment variables

### Database

- **MySQL** - Relational database

## Project Structure

```
gfg-campus-portal/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Custom styles
│   ├── js/
│   │   └── main.js            # Main JavaScript
│   └── images/                # Image assets
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── home.html              # Home page
│   ├── login.html             # Login page
│   ├── signup.html            # Signup page
│   ├── student_dashboard.html # Student dashboard
│   ├── admin_dashboard.html   # Admin dashboard
│   ├── leaderboard.html       # Leaderboard
│   ├── events.html            # Events page
│   ├── resources.html         # Resources page
│   ├── create_event.html      # Create event form
│   ├── edit_event.html        # Edit event form
│   ├── post_announcement.html # Post announcement form
│   ├── 404.html               # 404 error page
│   └── 500.html               # 500 error page
│
├── routes/                     # Route blueprints
│   ├── auth_routes.py         # Authentication routes
│   ├── student_routes.py      # Student routes
│   └── admin_routes.py        # Admin routes
│
├── models/                     # Data models
│   ├── user_model.py          # User model
│   ├── event_model.py         # Event model
│   └── announcement_model.py  # Announcement model
│
└── database/                   # Database configuration
    └── db_config.py           # Database setup
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- MySQL Server 5.7+
- Git

### Step 1: Clone Repository

```bash
cd gfg-campus-portal
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Database

Create MySQL database:

```sql
CREATE DATABASE gfg_portal;
```

### Step 5: Update Configuration

Create `.env` file in project root:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# MySQL Configuration
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your-password
MYSQL_DB=gfg_portal
MYSQL_PORT=3306
```

Or update `config.py` directly with your database credentials.

### Step 6: Initialize Database

Run the Flask application to automatically create tables:

```bash
python app.py
```

The application will create all necessary tables on first run.

### Step 7: Create Admin Account

1. Sign up as a student first
2. Update the user role in MySQL:

```sql
UPDATE users SET role='admin' WHERE email='your-email@example.com';
```

### Step 8: Run Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Default Login Credentials

After setup, you can create accounts through the sign-up page.

## Database Schema

### Users Table

- `id` - Primary key
- `name` - User full name
- `email` - Email address (unique)
- `password` - Hashed password
- `role` - student/admin
- `problems_solved` - Count of problems solved
- `points` - Total points earned
- `coding_streak` - Current streak
- `created_at` - Account creation timestamp

### Events Table

- `id` - Primary key
- `title` - Event name
- `description` - Event details
- `event_date` - Event date/time
- `location` - Event location
- `created_by` - Admin user ID
- `created_at` - Event creation timestamp

### Announcements Table

- `id` - Primary key
- `title` - Announcement title
- `message` - Announcement content
- `created_by` - Admin user ID
- `created_at` - Creation timestamp

### Event Registrations Table

- `id` - Primary key
- `user_id` - Student ID
- `event_id` - Event ID
- `registered_at` - Registration timestamp

### Progress Table

- `id` - Primary key
- `user_id` - Student ID
- `topic` - DSA topic
- `problems_solved` - Problems completed
- `updated_at` - Last update timestamp

## Usage

### For Students

1. **Sign Up** - Create account
2. **Dashboard** - View your stats and upcoming events
3. **Leaderboard** - See your ranking
4. **Events** - Browse and register for events
5. **Resources** - Access learning materials

### For Admins

1. **Dashboard** - View portal overview
2. **Create Event** - Add new events
3. **Post Announcement** - Share updates
4. **Manage Events** - Edit or delete events
5. **View Leaderboard** - Monitor student progress

## Features Explained

### Authentication System

- Secure signup with email validation
- Password hashing using bcrypt
- Session-based login
- Role-based access control

### Student Dashboard

- Real-time stats (problems solved, points, streak)
- Problem of the Day
- Top coders leaderboard
- Upcoming events
- Progress tracker
- Latest announcements

### Events System

- Students can register/unregister
- Admins can manage events
- Real-time registration count
- Event details and location

### Leaderboard

- Campus-wide ranking
- Problems solved count
- Total points
- Coding streak tracking
- Rank badges

### Progress Tracking

- Topic-wise progress bars
- DSA fundamentals coverage
- Points calculation
- Streak maintenance

## Configuration Options

### Security

- Enable HTTPS (set `SESSION_COOKIE_SECURE=True` in production)
- Change `SECRET_KEY` to a strong random value
- Use environment variables for sensitive data

### Database

- Configure connection pool size
- Set appropriate timeouts
- Enable query logging for debugging

### Performance

- Enable caching for leaderboard
- Optimize database queries
- Minify CSS/JS files for production

## API Endpoints

### Authentication

- `POST /signup` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Student Routes

- `GET /student/dashboard` - View dashboard
- `GET /student/leaderboard` - View leaderboard
- `GET /student/events` - View events
- `POST /student/register/<event_id>` - Register for event
- `POST /student/unregister/<event_id>` - Unregister from event
- `GET /student/resources` - View resources

### Admin Routes

- `GET /admin/dashboard` - View admin dashboard
- `GET /admin/create-event` - Create event form
- `POST /admin/create-event` - Submit create event
- `GET /admin/edit-event/<event_id>` - Edit event form
- `POST /admin/edit-event/<event_id>` - Submit edit event
- `POST /admin/delete-event/<event_id>` - Delete event
- `GET /admin/post-announcement` - Post announcement form
- `POST /admin/post-announcement` - Submit announcement
- `GET /admin/leaderboard` - View leaderboard

## Troubleshooting

### MySQL Connection Error

- Ensure MySQL server is running
- Check credentials in `.env` or `config.py`
- Verify database exists

### Port Already in Use

- Change port in `app.py`: `app.run(port=5001)`
- Or kill process using port 5000

### Module Import Error

- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Database Table Error

- Delete existing tables
- Restart application
- Tables will be recreated

## Future Enhancements

- [ ] Email notifications
- [ ] Problem difficulty levels
- [ ] User badges and achievements
- [ ] Code submission system
- [ ] Discussion forums
- [ ] Real-time notifications
- [ ] Mobile app
- [ ] API documentation
- [ ] Advanced analytics
- [ ] Problem tagging system

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:

- Create an issue in the repository
- Contact the development team
- Check documentation

## Credits

Built with ❤️ for the GeeksforGeeks Campus Community

## Deployment

### Using Heroku

1. Create Heroku account
2. Install Heroku CLI
3. Login: `heroku login`
4. Create app: `heroku create app-name`
5. Set environment variables: `heroku config:set MYSQL_HOST=...`
6. Deploy: `git push heroku main`

### Using DigitalOcean/AWS

- Use Gunicorn/Nginx for production
- Configure SSL/TLS
- Set up database backups
- Use environment variables for secrets

## Performance Tips

1. Enable browser caching
2. Use CDN for static files
3. Optimize database queries
4. Implement pagination
5. Use connection pooling
6. Enable gzip compression
7. Minimize CSS/JavaScript
8. Use database indexing

---

**Happy Coding!** 🚀
