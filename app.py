from flask import Flask, render_template, redirect, request, jsonify
from flask_bcrypt import Bcrypt
from sqlalchemy import select, insert
from db import engine
from models import users
import jwt
import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'

bcrypt = Bcrypt(app)


# ─── Helper: generate JWT token ───────────────────────────
def generate_token(user_id, email):
    payload = {
        'user_id': user_id,
        'email':   email,
        'exp':     datetime.datetime.utcnow() + datetime.timedelta(days=7)
    }
    token = jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')
    return token


# ─── Page routes (GET) ────────────────────────────────────
@app.route('/')
def home():
    return redirect('/login')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

@app.route('/search')
def search():
    return render_template('search.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')


# ─── POST /auth/register ──────────────────────────────────
@app.route('/auth/register', methods=['POST'])
def auth_register():
    data = request.get_json()

    # Validate required fields
    name     = data.get('name', '').strip()
    email    = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not name or not email or not password:
        return jsonify({'error': 'Name, email, and password are required'}), 400

    if len(password) < 8:
        return jsonify({'error': 'Password must be at least 8 characters'}), 400

    with engine.connect() as conn:

        # Check if email already exists
        existing = conn.execute(
            select(users).where(users.c.email == email)
        ).fetchone()

        if existing:
            return jsonify({'error': 'Email already registered'}), 409

        # Hash password and insert new user
        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

        result = conn.execute(
            insert(users).values(
                name          = name,
                email         = email,
                password_hash = password_hash
            )
        )
        conn.commit()

        new_user_id = result.inserted_primary_key[0]

    # Generate token
    token = generate_token(new_user_id, email)

    return jsonify({
        'message': 'Account created successfully',
        'token': token,
        'user': {
            'id':    new_user_id,
            'name':  name,
            'email': email
        }
    }), 201


# ─── POST /auth/login ─────────────────────────────────────
@app.route('/auth/login', methods=['POST'])
def auth_login():
    data = request.get_json()

    email    = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not email or not password:
        return jsonify({'error': 'Email and password are required'}), 400

    with engine.connect() as conn:

        # Find user by email
        user = conn.execute(
            select(users).where(users.c.email == email)
        ).fetchone()

        if not user:
            return jsonify({'error': 'Invalid email or password'}), 401

        # Check password
        if not bcrypt.check_password_hash(user.password_hash, password):
            return jsonify({'error': 'Invalid email or password'}), 401

    # Generate token
    token = generate_token(user.id, user.email)

    return jsonify({
        'message': 'Login successful',
        'token': token,
        'user': {
            'id':    user.id,
            'name':  user.name,
            'email': user.email
        }
    }), 200


# ─── Run ──────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)