from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection
import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    return len(password) >= 6

def register_user(name, email, password):
    if not name or not name.strip():
        return False, "Name is required"

    if not validate_email(email):
        return False, "Invalid email format"

    if not validate_password(password):
        return False, "Password must be at least 6 characters long"

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT id FROM users WHERE email = ?', (email,))
    if cursor.fetchone():
        conn.close()
        return False, "Email already registered"

    password_hash = generate_password_hash(password)

    try:
        cursor.execute(
            'INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)',
            (name.strip(), email.lower(), password_hash)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return True, user_id
    except Exception as e:
        conn.close()
        return False, str(e)

def login_user(email, password):
    if not email or not password:
        return False, "Email and password are required"

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT id, name, email, password_hash FROM users WHERE email = ?', (email.lower(),))
    user = cursor.fetchone()
    conn.close()

    if not user:
        return False, "Invalid email or password"

    if not check_password_hash(user['password_hash'], password):
        return False, "Invalid email or password"

    return True, {
        'id': user['id'],
        'name': user['name'],
        'email': user['email']
    }

def get_user_by_id(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, email FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()

    if user:
        return dict(user)
    return None
