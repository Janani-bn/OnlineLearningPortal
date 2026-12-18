# Quick Start Guide

## Run the Application

### Option 1: Automated Setup (Recommended)

**On macOS/Linux:**
```bash
./run.sh
```

**On Windows:**
```
run.bat
```

### Option 2: Manual Setup

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database:**
   ```bash
   cd backend
   python load_sample_data.py
   ```

3. **Start Server:**
   ```bash
   python app.py
   ```

4. **Open Frontend:**
   - Open `frontend/register.html` in your browser

## First Steps

1. **Register** - Create a new account at `register.html`
2. **Login** - Sign in with your credentials
3. **Browse** - Explore 5 pre-loaded courses
4. **Enroll** - Click "View Course" then "Enroll in Course"
5. **Learn** - Go to "My Courses" and start learning
6. **Track** - Mark lessons complete and watch your progress

## Test Credentials

You'll need to create your own account. Example:
- Name: `Test User`
- Email: `test@example.com`
- Password: `password123` (min 6 chars)

## URLs

- **Backend API**: http://localhost:5000
- **Frontend**: Open HTML files directly or use a local server

## Troubleshooting

**Server won't start?**
- Check if port 5000 is available
- Try: `lsof -i :5000` to check what's using it

**Database error?**
- Run `python backend/load_sample_data.py` again

**Can't see courses?**
- Make sure Flask server is running
- Check browser console for errors
- Verify CORS is enabled

## Sample Courses Included

1. Introduction to Python Programming (6 lessons)
2. Web Development Fundamentals (7 lessons)
3. Database Design and SQL (5 lessons)
4. Introduction to Machine Learning (8 lessons)
5. Mobile App Development with React Native (6 lessons)

Total: 32 lessons ready to explore!

---

For detailed documentation, see README.md
