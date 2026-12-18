import json
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from database import get_db_connection, init_db

def load_sample_courses():
    init_db()

    with open(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'sample_courses.json'), 'r') as f:
        data = json.load(f)

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) as count FROM courses')
    if cursor.fetchone()['count'] > 0:
        print("Sample data already loaded. Skipping...")
        conn.close()
        return

    for course_data in data['courses']:
        cursor.execute(
            'INSERT INTO courses (title, description, instructor, duration) VALUES (?, ?, ?, ?)',
            (course_data['title'], course_data['description'],
             course_data['instructor'], course_data['duration'])
        )
        course_id = cursor.lastrowid

        for lesson in course_data['lessons']:
            cursor.execute(
                'INSERT INTO lessons (course_id, title, content, lesson_order) VALUES (?, ?, ?, ?)',
                (course_id, lesson['title'], lesson['content'], lesson['lesson_order'])
            )

        print(f"Loaded course: {course_data['title']} with {len(course_data['lessons'])} lessons")

    conn.commit()
    conn.close()
    print("Sample data loaded successfully!")

if __name__ == '__main__':
    load_sample_courses()
