import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "super_secret_key"

# MongoDB Setup
# Assuming MongoDB is running locally on default port
client = MongoClient('mongodb://localhost:27017/')
db = client['oneplace']
users_collection = db['users']
courses_collection = db['courses']

chapters_collection = db['chapters']
user_progress_collection = db['user_progress']

# Flask-Login Setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.username = user_data['username']
        self.email = user_data['email']
        self.role = user_data['role']

@login_manager.user_loader
def load_user(user_id):
    user_data = users_collection.find_one({'_id': ObjectId(user_id)})
    if user_data:
        return User(user_data)
    return None

def seed_courses():
    if courses_collection.count_documents({}) == 0:
        initial_courses = [
            {"title": "Introduction to Programming", "desc": "Learn the basics of coding with Python.", "icon": "fa-code"},
            {"title": "Data Structures", "desc": "Understand essential data structures.", "icon": "fa-sitemap"},
            {"title": "Web Development Basics", "desc": "Explore HTML, CSS, and JS.", "icon": "fa-globe"},
            {"title": "Network Structures", "desc": "Learn network topologies.", "icon": "fa-network-wired"},
            {"title": "Introduction to Databases", "desc": "Learn about SQL.", "icon": "fa-database"},
            {"title": "Machine Learning 101", "desc": "Dive into ML.", "icon": "fa-brain"},
            {"title": "Cybersecurity Essentials", "desc": "Protecting systems.", "icon": "fa-shield-halved"},
            {"title": "Mobile App Development", "desc": "React Native or Flutter.", "icon": "fa-mobile-screen"}
        ]
        courses_collection.insert_many(initial_courses)
        
        # Seed 3 chapters per course
        for course in courses_collection.find():
            chapters = []
            for i in range(1, 4):
                chapters.append({
                    'course_id': str(course['_id']),
                    'title': f'Chapter {i}',
                    'content': f'Core concepts of {course["title"]}.',
                })
            chapters_collection.insert_many(chapters)

# Seed courses on startup
seed_courses()

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/dashboard')
@login_required
def dashboard():
    courses = list(courses_collection.find())
    return render_template('dashboard.html', courses=courses)

@app.route('/api/courses/<course_id>/chapters')
@login_required
def get_chapters(course_id):
    chapters = list(chapters_collection.find({'course_id': course_id}, {'_id': 1, 'title': 1, 'content': 1}))
    for chap in chapters:
        chap['_id'] = str(chap['_id'])
    return jsonify(chapters)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        
        user_data = users_collection.find_one({'username': username, 'role': role})
        
        if user_data and check_password_hash(user_data['password'], password):
            user = User(user_data)
            login_user(user)
            flash('Logged in successfully!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username, password, or role.', 'error')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')
        # ... other fields can be captured similarly
        
        # Check if user exists
        if users_collection.find_one({'username': username}):
            flash('Username already exists. Please choose a different one.', 'error')
            return redirect(url_for('register'))
            
        hashed_password = generate_password_hash(password)
        
        new_user = {
            'username': username,
            'email': email,
            'password': hashed_password,
            'role': role
        }
        
        users_collection.insert_one(new_user)
        flash(f"Account created for {username}! You can now log in.", "success")
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('index'))

@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')

if __name__ == '__main__':
    app.run(debug=True)
