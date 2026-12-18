from flask import Flask, request, jsonify, session
from flask_cors import CORS
from database import init_db, get_db_connection
from auth import register_user, login_user, get_user_by_id
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app, supports_credentials=True)

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')

    success, result = register_user(name, email, password)

    if success:
        return jsonify({'message': 'Registration successful', 'user_id': result}), 201
    else:
        return jsonify({'error': result}), 400

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    email = data.get('email', '').strip()
    password = data.get('password', '')

    success, result = login_user(email, password)

    if success:
        session['user_id'] = result['id']
        return jsonify({'message': 'Login successful', 'user': result}), 200
    else:
        return jsonify({'error': result}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    session.pop('user_id', None)
    return jsonify({'message': 'Logged out successfully'}), 200

@app.route('/api/me', methods=['GET'])
def get_current_user():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401

    user = get_user_by_id(user_id)
    if user:
        return jsonify({'user': user}), 200
    else:
        return jsonify({'error': 'User not found'}), 404

@app.route('/api/courses', methods=['GET'])
def get_courses():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM courses ORDER BY created_at DESC')
    courses = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return jsonify({'courses': courses}), 200

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course_details(course_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM courses WHERE id = ?', (course_id,))
    course = cursor.fetchone()

    if not course:
        conn.close()
        return jsonify({'error': 'Course not found'}), 404

    course_dict = dict(course)

    cursor.execute(
        'SELECT * FROM lessons WHERE course_id = ? ORDER BY lesson_order',
        (course_id,)
    )
    lessons = [dict(row) for row in cursor.fetchall()]

    course_dict['lessons'] = lessons
    conn.close()

    return jsonify({'course': course_dict}), 200

@app.route('/api/courses/<int:course_id>/enroll', methods=['POST'])
def enroll_course(course_id):
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT id FROM courses WHERE id = ?', (course_id,))
    if not cursor.fetchone():
        conn.close()
        return jsonify({'error': 'Course not found'}), 404

    cursor.execute(
        'SELECT id FROM enrollments WHERE user_id = ? AND course_id = ?',
        (user_id, course_id)
    )
    if cursor.fetchone():
        conn.close()
        return jsonify({'error': 'Already enrolled in this course'}), 400

    try:
        cursor.execute(
            'INSERT INTO enrollments (user_id, course_id) VALUES (?, ?)',
            (user_id, course_id)
        )
        conn.commit()
        conn.close()
        return jsonify({'message': 'Enrolled successfully'}), 201
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

@app.route('/api/my-courses', methods=['GET'])
def get_my_courses():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT c.*, e.enrolled_date
        FROM courses c
        JOIN enrollments e ON c.id = e.course_id
        WHERE e.user_id = ?
        ORDER BY e.enrolled_date DESC
    ''', (user_id,))

    courses = []
    for row in cursor.fetchall():
        course = dict(row)

        cursor.execute(
            'SELECT COUNT(*) as total FROM lessons WHERE course_id = ?',
            (course['id'],)
        )
        total_lessons = cursor.fetchone()['total']

        cursor.execute('''
            SELECT COUNT(*) as completed
            FROM progress p
            JOIN lessons l ON p.lesson_id = l.id
            WHERE p.user_id = ? AND l.course_id = ? AND p.completed = 1
        ''', (user_id, course['id']))
        completed_lessons = cursor.fetchone()['completed']

        progress = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0

        course['total_lessons'] = total_lessons
        course['completed_lessons'] = completed_lessons
        course['progress'] = round(progress, 2)

        courses.append(course)

    conn.close()
    return jsonify({'courses': courses}), 200

@app.route('/api/lessons/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM lessons WHERE id = ?', (lesson_id,))
    lesson = cursor.fetchone()

    if not lesson:
        conn.close()
        return jsonify({'error': 'Lesson not found'}), 404

    lesson_dict = dict(lesson)

    cursor.execute(
        'SELECT completed FROM progress WHERE user_id = ? AND lesson_id = ?',
        (user_id, lesson_id)
    )
    progress = cursor.fetchone()
    lesson_dict['completed'] = bool(progress['completed']) if progress else False

    cursor.execute(
        'SELECT id FROM lessons WHERE course_id = ? AND lesson_order < ? ORDER BY lesson_order DESC LIMIT 1',
        (lesson_dict['course_id'], lesson_dict['lesson_order'])
    )
    prev_lesson = cursor.fetchone()
    lesson_dict['prev_lesson_id'] = prev_lesson['id'] if prev_lesson else None

    cursor.execute(
        'SELECT id FROM lessons WHERE course_id = ? AND lesson_order > ? ORDER BY lesson_order ASC LIMIT 1',
        (lesson_dict['course_id'], lesson_dict['lesson_order'])
    )
    next_lesson = cursor.fetchone()
    lesson_dict['next_lesson_id'] = next_lesson['id'] if next_lesson else None

    conn.close()
    return jsonify({'lesson': lesson_dict}), 200

@app.route('/api/lessons/<int:lesson_id>/complete', methods=['POST'])
def complete_lesson(lesson_id):
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT id FROM lessons WHERE id = ?', (lesson_id,))
    if not cursor.fetchone():
        conn.close()
        return jsonify({'error': 'Lesson not found'}), 404

    cursor.execute(
        'SELECT id, completed FROM progress WHERE user_id = ? AND lesson_id = ?',
        (user_id, lesson_id)
    )
    existing = cursor.fetchone()

    try:
        if existing:
            cursor.execute(
                'UPDATE progress SET completed = 1, completed_date = ? WHERE id = ?',
                (datetime.now(), existing['id'])
            )
        else:
            cursor.execute(
                'INSERT INTO progress (user_id, lesson_id, completed, completed_date) VALUES (?, ?, 1, ?)',
                (user_id, lesson_id, datetime.now())
            )

        conn.commit()
        conn.close()
        return jsonify({'message': 'Lesson marked as complete'}), 200
    except Exception as e:
        conn.close()
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
