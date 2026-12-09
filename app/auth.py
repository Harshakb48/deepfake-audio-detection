from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import UserMixin, login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash

# In-memory user store
# Structure:
# users[username] = {
#     'id': '1',
#     'name': 'John Doe',
#     'email': 'john@example.com',
#     'organization': 'ABC University',
#     'password': 'hashedpw'
# }
users = {}

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

class User(UserMixin):
    def __init__(self, id_, username, name):
        self.id = id_
        self.username = username
        self.name = name

def load_user(user_id):
    for username, info in users.items():
        if str(info.get('id')) == str(user_id):
            return User(info['id'], username, info.get('name', username))
    return None

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = (request.form.get('name') or '').strip()
        email = (request.form.get('email') or '').strip()
        username = (request.form.get('username') or '').strip()
        organization = (request.form.get('organization') or '').strip()
        password = request.form.get('password')
        confirm = request.form.get('confirm')

        # Validation
        if not all([name, email, username, password, confirm]):
            flash('Please fill in all required fields.', 'danger')
            return redirect(url_for('auth.register'))
        if password != confirm:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('auth.register'))
        if username in users:
            flash('Username already exists.', 'warning')
            return redirect(url_for('auth.register'))

        uid = str(len(users) + 1)
        users[username] = {
            'id': uid,
            'name': name,
            'email': email,
            'organization': organization,
            'password': generate_password_hash(password)
        }

        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = (request.form.get('username') or '').strip()
        password = request.form.get('password') or ''

        user = users.get(username)
        if user and check_password_hash(user['password'], password):
            user_obj = User(user['id'], username, user.get('name', username))
            login_user(user_obj)
            flash(f'Welcome back, {user.get("name", username)}!', 'success')
            return redirect(url_for('main.dashboard'))
        flash('Invalid credentials. Please try again.', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.home'))
