# Manual Test Cases for Learning Portal

## Test Environment
- Browser: Chrome/Firefox/Safari
- Screen sizes tested: Desktop (1920x1080), Tablet (768x1024), Mobile (375x667)
- Backend: Flask development server on localhost:5000
- Database: SQLite

---

## 1. Registration Tests

### Test Case 1.1: Successful Registration
**Steps:**
1. Navigate to register.html
2. Enter valid name: "John Doe"
3. Enter valid email: "john@example.com"
4. Enter valid password: "password123"
5. Click Register

**Expected Result:** 
- Success message displayed
- Redirected to login page after 1.5 seconds
- User data saved in database

**Status:** [ ] Pass [ ] Fail

---

### Test Case 1.2: Registration with Invalid Email
**Steps:**
1. Navigate to register.html
2. Enter name: "Jane Doe"
3. Enter invalid email: "invalid-email"
4. Enter password: "password123"
5. Click Register

**Expected Result:**
- Error message: "Invalid email format"
- No database entry created

**Status:** [ ] Pass [ ] Fail

---

### Test Case 1.3: Registration with Short Password
**Steps:**
1. Navigate to register.html
2. Enter name: "Test User"
3. Enter email: "test@example.com"
4. Enter password: "12345" (less than 6 characters)
5. Click Register

**Expected Result:**
- Error message: "Password must be at least 6 characters long"

**Status:** [ ] Pass [ ] Fail

---

### Test Case 1.4: Registration with Duplicate Email
**Steps:**
1. Register user with email "duplicate@example.com"
2. Try to register another user with same email

**Expected Result:**
- Error message: "Email already registered"

**Status:** [ ] Pass [ ] Fail

---

## 2. Login Tests

### Test Case 2.1: Successful Login
**Steps:**
1. Navigate to login.html
2. Enter registered email
3. Enter correct password
4. Click Login

**Expected Result:**
- Redirected to index.html (course catalog)
- User name displayed in navigation
- Session created

**Status:** [ ] Pass [ ] Fail

---

### Test Case 2.2: Login with Wrong Password
**Steps:**
1. Navigate to login.html
2. Enter registered email
3. Enter wrong password
4. Click Login

**Expected Result:**
- Error message: "Invalid email or password"
- Remain on login page

**Status:** [ ] Pass [ ] Fail

---

### Test Case 2.3: Login with Unregistered Email
**Steps:**
1. Navigate to login.html
2. Enter unregistered email
3. Enter any password
4. Click Login

**Expected Result:**
- Error message: "Invalid email or password"

**Status:** [ ] Pass [ ] Fail

---

## 3. Course Catalog Tests

### Test Case 3.1: View All Courses
**Steps:**
1. Login successfully
2. View course catalog on index.html

**Expected Result:**
- All courses displayed in grid layout
- Each course shows: title, description, instructor, duration
- "View Course" button visible on each card

**Status:** [ ] Pass [ ] Fail

---

### Test Case 3.2: Course Card Hover Effect
**Steps:**
1. Navigate to course catalog
2. Hover over a course card

**Expected Result:**
- Card lifts up slightly (transform effect)
- Shadow becomes more prominent

**Status:** [ ] Pass [ ] Fail

---

## 4. Course Detail Tests

### Test Case 4.1: View Course Details
**Steps:**
1. Click "View Course" on any course
2. Observe course detail page

**Expected Result:**
- Course title, description, instructor, duration displayed
- List of lessons with order numbers shown
- "Enroll in Course" button visible

**Status:** [ ] Pass [ ] Fail

---

### Test Case 4.2: Enroll in Course
**Steps:**
1. Navigate to course detail page
2. Click "Enroll in Course" button

**Expected Result:**
- Success message displayed
- Redirected to dashboard after 1.5 seconds
- Enrollment saved in database

**Status:** [ ] Pass [ ] Fail

---

### Test Case 4.3: Duplicate Enrollment Prevention
**Steps:**
1. Enroll in a course
2. Navigate back to same course detail page
3. Try to enroll again

**Expected Result:**
- Error message: "Already enrolled in this course"

**Status:** [ ] Pass [ ] Fail

---

## 5. My Courses (Dashboard) Tests

### Test Case 5.1: View Enrolled Courses
**Steps:**
1. Enroll in 2-3 courses
2. Navigate to dashboard.html

**Expected Result:**
- All enrolled courses displayed
- Progress bar showing 0% for new enrollments
- "Continue Learning" button visible

**Status:** [ ] Pass [ ] Fail

---

### Test Case 5.2: Empty Dashboard State
**Steps:**
1. Login with new account (no enrollments)
2. Navigate to dashboard

**Expected Result:**
- Empty state message displayed
- "Browse Courses" button shown

**Status:** [ ] Pass [ ] Fail

---

### Test Case 5.3: Progress Bar Display
**Steps:**
1. Complete some lessons in a course
2. View dashboard

**Expected Result:**
- Progress bar shows correct percentage
- Completed lessons count displayed
- 100% shows "Completed" badge

**Status:** [ ] Pass [ ] Fail

---

## 6. Lesson Tests

### Test Case 6.1: View First Lesson
**Steps:**
1. From dashboard, click "Continue Learning"
2. Observe lesson page

**Expected Result:**
- Lesson title and content displayed
- "Mark as Complete" button visible
- Video links (if present) are clickable
- No "Previous" button (first lesson)
- "Next" button visible if more lessons exist

**Status:** [ ] Pass [ ] Fail

---

### Test Case 6.2: Mark Lesson as Complete
**Steps:**
1. Open any lesson
2. Click "Mark as Complete"

**Expected Result:**
- Success message displayed
- Button changes to "Completed ✓" and disabled
- Completion badge appears
- Progress updated in database

**Status:** [ ] Pass [ ] Fail

---

### Test Case 6.3: Navigate Between Lessons
**Steps:**
1. Open a middle lesson in a course
2. Click "Previous Lesson"
3. Click "Next Lesson"

**Expected Result:**
- Correctly navigates to previous/next lessons
- Lesson content updates
- Completion status preserved

**Status:** [ ] Pass [ ] Fail

---

### Test Case 6.4: Lesson Content Formatting
**Steps:**
1. Open lesson with video links
2. Observe content formatting

**Expected Result:**
- Text properly formatted with line breaks
- Video links displayed with 📹 icon
- Links open in new tab

**Status:** [ ] Pass [ ] Fail

---

## 7. Navigation Tests

### Test Case 7.1: Navigation Menu Links
**Steps:**
1. Click each navigation menu item
2. Verify navigation

**Expected Result:**
- "Courses" goes to index.html
- "My Courses" goes to dashboard.html
- All links work correctly

**Status:** [ ] Pass [ ] Fail

---

### Test Case 7.2: Logout Functionality
**Steps:**
1. Click "Logout" button
2. Try to navigate back

**Expected Result:**
- Redirected to login page
- Session cleared
- Cannot access protected pages without logging in

**Status:** [ ] Pass [ ] Fail

---

### Test Case 7.3: Breadcrumb Navigation
**Steps:**
1. Navigate through: Courses → Course Detail → Lesson
2. Use breadcrumb links to go back

**Expected Result:**
- Breadcrumbs show current path
- Links navigate correctly

**Status:** [ ] Pass [ ] Fail

---

## 8. Responsive Design Tests

### Test Case 8.1: Mobile View (375px width)
**Steps:**
1. Resize browser to 375px width or use mobile device
2. Navigate through all pages

**Expected Result:**
- Navigation menu stacks vertically
- Course cards show in single column
- All buttons at least 44px tall
- Text readable without zooming
- No horizontal scrolling

**Status:** [ ] Pass [ ] Fail

---

### Test Case 8.2: Tablet View (768px width)
**Steps:**
1. Resize browser to 768px width
2. Navigate through all pages

**Expected Result:**
- Appropriate layout adjustments
- Course cards in 2 columns
- Navigation adapts properly

**Status:** [ ] Pass [ ] Fail

---

### Test Case 8.3: Desktop View (1920px width)
**Steps:**
1. View on desktop resolution
2. Check all pages

**Expected Result:**
- Maximum width container (1200px)
- Course cards in 3+ columns
- Optimal spacing and layout

**Status:** [ ] Pass [ ] Fail

---

## 9. Data Persistence Tests

### Test Case 9.1: Data Survives Server Restart
**Steps:**
1. Register user and enroll in courses
2. Complete some lessons
3. Stop Flask server
4. Start Flask server
5. Login again

**Expected Result:**
- All user data preserved
- Enrollments and progress intact
- Can continue where left off

**Status:** [ ] Pass [ ] Fail

---

### Test Case 9.2: Page Refresh
**Steps:**
1. Navigate to any page
2. Refresh browser (F5)

**Expected Result:**
- Page reloads correctly
- Data still displayed
- No errors

**Status:** [ ] Pass [ ] Fail

---

## 10. Input Validation Tests

### Test Case 10.1: Empty Form Fields
**Steps:**
1. Try to submit forms with empty fields

**Expected Result:**
- HTML5 validation prevents submission
- Appropriate error messages

**Status:** [ ] Pass [ ] Fail

---

### Test Case 10.2: XSS Prevention
**Steps:**
1. Try to enter `<script>alert('XSS')</script>` in name field
2. Register and view in UI

**Expected Result:**
- Script not executed
- Text displayed as plain text (escaped)

**Status:** [ ] Pass [ ] Fail

---

## 11. Full Workflow Test

### Test Case 11.1: Complete User Journey
**Steps:**
1. Register new account
2. Login
3. Browse course catalog
4. Enroll in a course
5. Complete all lessons in that course
6. Check dashboard shows 100% completion

**Expected Result:**
- Entire workflow works smoothly
- Progress tracked correctly
- 100% completion badge displayed

**Status:** [ ] Pass [ ] Fail

---

## 12. API Tests (Using Postman)

### Test Case 12.1: POST /api/register
**Request:**
```json
{
  "name": "API Test User",
  "email": "apitest@example.com",
  "password": "testpass123"
}
```

**Expected Response:** 201 Created
```json
{
  "message": "Registration successful",
  "user_id": 1
}
```

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.2: POST /api/login
**Request:**
```json
{
  "email": "apitest@example.com",
  "password": "testpass123"
}
```

**Expected Response:** 200 OK
```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "name": "API Test User",
    "email": "apitest@example.com"
  }
}
```

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.3: GET /api/courses
**Expected Response:** 200 OK
```json
{
  "courses": [...]
}
```

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.4: GET /api/courses/:id
**Expected Response:** 200 OK with course details and lessons

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.5: POST /api/courses/:id/enroll (authenticated)
**Expected Response:** 201 Created
```json
{
  "message": "Enrolled successfully"
}
```

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.6: GET /api/my-courses (authenticated)
**Expected Response:** 200 OK with enrolled courses and progress

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.7: GET /api/lessons/:id (authenticated)
**Expected Response:** 200 OK with lesson content and completion status

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.8: POST /api/lessons/:id/complete (authenticated)
**Expected Response:** 200 OK
```json
{
  "message": "Lesson marked as complete"
}
```

**Status:** [ ] Pass [ ] Fail

---

### Test Case 12.9: Unauthorized Access
**Steps:** Try to access protected endpoints without authentication

**Expected Response:** 401 Unauthorized
```json
{
  "error": "Not authenticated"
}
```

**Status:** [ ] Pass [ ] Fail

---

## Test Summary

Total Tests: 40+
Passed: ___
Failed: ___
Pass Rate: ___%

## Notes
- Record any bugs found during testing
- Document any unexpected behavior
- Note browser compatibility issues
