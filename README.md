# Learning Portal - Online Course Management System

A full-stack web application for online learning with course enrollment, lesson tracking, and progress monitoring.

## Features

### Core Features ✅
- **User Authentication**: Secure registration and login with password hashing (bcrypt)
- **Course Catalog**: Browse available courses with title, description, instructor, and duration
- **Course Details**: View detailed course information with complete lesson list
- **Enrollment System**: Enroll in courses with duplicate enrollment prevention
- **My Courses Dashboard**: View all enrolled courses with progress tracking
- **Lesson Viewer**: Study lessons with text content and video links
- **Progress Tracking**: Mark lessons as complete and view progress bars (percentage-based)
- **Responsive Design**: Mobile-friendly interface using CSS Flexbox/Grid
- **Input Validation**: Client and server-side validation with clear error messages
- **Data Persistence**: SQLite database for permanent data storage

### Optional Features (Not Implemented)
- Search and filter courses
- Course completion certificates
- Quizzes per lesson
- Admin dashboard
- Course ratings and reviews

## Technology Stack

### Frontend
- HTML5
- CSS3 (Flexbox, Grid, Media Queries)
- JavaScript (Vanilla JS with Fetch API)

### Backend
- Python 3.x
- Flask (Web Framework)
- Flask-CORS (Cross-Origin Resource Sharing)
- Werkzeug (Password Hashing)

### Database
- SQLite3

### Tools
- Postman (API Testing)
- Browser DevTools (Responsive Testing)

## Project Structure

```
learning-portal/
├── frontend/
│   ├── index.html          # Home page with course catalog
│   ├── course.html         # Course details and lesson list
│   ├── lesson.html         # Lesson content with navigation
│   ├── dashboard.html      # My Courses with progress bars
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   ├── style.css           # Responsive styling
│   └── script.js           # API calls and utilities
├── backend/
│   ├── app.py              # Flask server and API routes
│   ├── models.py           # Database models (not used in this implementation)
│   ├── auth.py             # Authentication and validation
│   ├── database.py         # Database setup and connection
│   └── load_sample_data.py # Script to load sample courses
├── database/
│   └── portal.db           # SQLite database (created on first run)
├── data/
│   └── sample_courses.json # Sample courses with lessons
├── tests/
│   └── test_cases.md       # Manual test cases documentation
├── screenshots/            # Desktop and mobile screenshots
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore file
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Courses Table
```sql
CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    instructor TEXT NOT NULL,
    duration TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Lessons Table
```sql
CREATE TABLE lessons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    lesson_order INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (course_id) REFERENCES courses (id)
);
```

### Enrollments Table
```sql
CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    enrolled_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (course_id) REFERENCES courses (id),
    UNIQUE(user_id, course_id)
);
```

### Progress Table
```sql
CREATE TABLE progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    lesson_id INTEGER NOT NULL,
    completed BOOLEAN DEFAULT 0,
    completed_date TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (lesson_id) REFERENCES lessons (id),
    UNIQUE(user_id, lesson_id)
);
```

## API Endpoints

### Authentication
- `POST /api/register` - Create new account
- `POST /api/login` - Login user
- `POST /api/logout` - Logout user
- `GET /api/me` - Get current user info

### Courses
- `GET /api/courses` - List all courses
- `GET /api/courses/<id>` - Get course details with lessons
- `POST /api/courses/<id>/enroll` - Enroll in course (authenticated)

### My Courses
- `GET /api/my-courses` - Get enrolled courses with progress (authenticated)

### Lessons
- `GET /api/lessons/<id>` - Get lesson content (authenticated)
- `POST /api/lessons/<id>/complete` - Mark lesson as complete (authenticated)

### Response Codes
- `200` - Success
- `201` - Created
- `400` - Bad Request (validation error)
- `401` - Unauthorized (not logged in)
- `404` - Not Found
- `409` - Conflict (duplicate enrollment)

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd learning-portal
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables (optional)**
   ```bash
   cp .env.example .env
   # Edit .env and change SECRET_KEY
   ```

5. **Initialize database and load sample data**
   ```bash
   cd backend
   python load_sample_data.py
   ```

6. **Start the Flask server**
   ```bash
   python app.py
   ```
   
   Server will start at: `http://localhost:5000`

7. **Open the frontend**
   - Open `frontend/register.html` in your browser
   - Or use a local web server:
     ```bash
     cd frontend
     python3 -m http.server 8000
     ```
   - Then navigate to: `http://localhost:8000/register.html`

## Usage Guide

### First Time Setup

1. **Register an Account**
   - Open register.html
   - Enter your name, email, and password (min 6 characters)
   - Click "Register"

2. **Login**
   - After registration, you'll be redirected to login
   - Enter your email and password
   - Click "Login"

3. **Browse Courses**
   - You'll land on the course catalog
   - View all available courses with descriptions

4. **Enroll in a Course**
   - Click "View Course" on any course card
   - Review course details and lessons
   - Click "Enroll in Course"

5. **Study Lessons**
   - Go to "My Courses" from navigation
   - Click "Continue Learning" on any enrolled course
   - Read lesson content and watch videos
   - Click "Mark as Complete" when done

6. **Track Progress**
   - View your progress on the dashboard
   - See percentage completion for each course
   - Continue until you reach 100%

### Sample Data

The application comes with 5 pre-loaded courses:

1. **Introduction to Python Programming** (8 weeks, 6 lessons)
2. **Web Development Fundamentals** (10 weeks, 7 lessons)
3. **Database Design and SQL** (6 weeks, 5 lessons)
4. **Introduction to Machine Learning** (12 weeks, 8 lessons)
5. **Mobile App Development with React Native** (10 weeks, 6 lessons)

### Test Accounts (For Testing)

After running the application, register your own test accounts. Sample credentials:
- Email: `student@example.com`
- Password: `password123`

## Testing

### Manual Testing

Refer to `tests/test_cases.md` for comprehensive test cases covering:
- Registration and login
- Course browsing and enrollment
- Lesson viewing and completion
- Progress tracking
- Responsive design
- Input validation
- Full user workflow

### API Testing with Postman

1. Import the following endpoints:
   - Base URL: `http://localhost:5000/api`
   - Enable "Send credentials with requests" for authenticated endpoints

2. Test sequence:
   ```
   1. POST /register (create account)
   2. POST /login (get session)
   3. GET /courses (view courses)
   4. GET /courses/1 (view course details)
   5. POST /courses/1/enroll (enroll)
   6. GET /my-courses (view enrollments)
   7. GET /lessons/1 (view lesson)
   8. POST /lessons/1/complete (mark complete)
   ```

### Responsive Testing

Test on the following screen sizes:
- **Mobile**: 375x667 (iPhone SE)
- **Tablet**: 768x1024 (iPad)
- **Desktop**: 1920x1080 (Full HD)

Use browser DevTools device emulation for testing.

## Security Features

- **Password Hashing**: Uses Werkzeug's `generate_password_hash` with strong defaults
- **Session Management**: Flask sessions with secure secret key
- **Input Validation**: Server-side and client-side validation
- **XSS Prevention**: HTML escaping for user-generated content
- **SQL Injection Prevention**: Parameterized queries with SQLite
- **CORS**: Configured for development (restrict in production)

## Deployment Notes

For production deployment:

1. **Change SECRET_KEY**: Use a strong random key
   ```bash
   python -c "import os; print(os.urandom(24).hex())"
   ```

2. **Disable Debug Mode**: In `app.py`, set `debug=False`

3. **Use Production Server**: Replace Flask dev server with Gunicorn or uWSGI

4. **Configure CORS**: Restrict origins to your frontend domain

5. **Use HTTPS**: Enable SSL/TLS for secure connections

6. **Database**: Consider PostgreSQL or MySQL for production

7. **Environment Variables**: Use proper secrets management

## Troubleshooting

### Common Issues

**Issue**: "Failed to load courses"
- **Solution**: Ensure Flask server is running on port 5000
- Check browser console for CORS errors

**Issue**: "Not authenticated" error
- **Solution**: Login again, check session cookies are enabled

**Issue**: Database locked error
- **Solution**: Close other connections to portal.db

**Issue**: Empty course catalog
- **Solution**: Run `python backend/load_sample_data.py`

**Issue**: CSS not loading
- **Solution**: Check file paths, ensure frontend files are in same directory

## Future Enhancements

Possible additions for future versions:

1. **Search and Filtering**: Search courses by title, filter by category/level
2. **Course Certificates**: Generate completion certificates (PDF)
3. **Quizzes**: Add quiz questions per lesson with scoring
4. **Admin Dashboard**: Manage courses, lessons, and users
5. **Course Ratings**: Let students rate and review courses
6. **Discussion Forum**: Enable student discussions per course
7. **Email Notifications**: Send enrollment confirmations and reminders
8. **Video Upload**: Allow instructors to upload video files
9. **User Profiles**: Extended user profiles with avatars
10. **Social Features**: Share progress, achievements

## Contributing

This is a learning project. Feel free to:
- Report bugs
- Suggest features
- Submit improvements
- Use as learning material

## License

This project is created for educational purposes. Feel free to use and modify as needed.

## Credits

**Developer**: Learning Portal Team  
**Project Type**: Full-Stack Web Application  
**Purpose**: Skill Assessment / Portfolio Project  
**Date**: 2026

## Contact

For questions or feedback:
- Create an issue in the repository
- Email: [your-email@example.com]

---

**Note**: This README assumes the project is set up according to the specifications in the project brief. All features have been implemented as per requirements.
