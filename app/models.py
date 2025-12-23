import json
import os
from werkzeug.security import generate_password_hash, check_password_hash

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

class User:
    def __init__(self, id, username, email, password_hash, role='guest'):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.role = role

    @property
    def is_authenticated(self):
        return True

    @property
    def is_active(self):
        return True

    @property
    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.id)

    @staticmethod
    def get(user_id):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r') as f:
            users = json.load(f)
        user_data = next((u for u in users if u['id'] == int(user_id)), None)
        if user_data:
            return User(user_data['id'], user_data['username'], user_data['email'], user_data['password_hash'], user_data.get('role', 'guest'))
        return None

    @staticmethod
    def find_by_username(username):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r') as f:
            users = json.load(f)
        user_data = next((u for u in users if u['username'] == username), None)
        if user_data:
            return User(user_data['id'], user_data['username'], user_data['email'], user_data['password_hash'], user_data.get('role', 'guest'))
        return None

    @staticmethod
    def create(username, email, password, role='guest'):
        with open(os.path.join(DATA_DIR, 'users.json'), 'r+') as f:
            users = json.load(f)
            new_user = {
                'id': len(users) + 1,
                'username': username,
                'email': email,
                'password_hash': generate_password_hash(password),
                'role': role
            }
            users.append(new_user)
            f.seek(0)
            json.dump(users, f, indent=4)
        return User(new_user['id'], new_user['username'], new_user['email'], new_user['password_hash'], new_user['role'])

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Project:
    def __init__(self, id, name, goals, timeline, team):
        self.id = id
        self.name = name
        self.goals = goals
        self.timeline = timeline
        self.team = team

    @staticmethod
    def get_all():
        with open(os.path.join(DATA_DIR, 'projects.json'), 'r') as f:
            projects_data = json.load(f)
        return [Project(**p) for p in projects_data]
