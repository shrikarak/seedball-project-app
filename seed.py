import json
import os
from werkzeug.security import generate_password_hash

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def create_sample_data():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    users = [
        {'id': 1, 'username': 'admin', 'email': 'admin@example.com', 'password_hash': generate_password_hash('admin'), 'role': 'admin'},
        {'id': 2, 'username': 'manager', 'email': 'manager@example.com', 'password_hash': generate_password_hash('manager'), 'role': 'manager'},
        {'id': 3, 'username': 'volunteer', 'email': 'volunteer@example.com', 'password_hash': generate_password_hash('volunteer'), 'role': 'volunteer'}
    ]

    with open(os.path.join(DATA_DIR, 'users.json'), 'w') as f:
        json.dump(users, f, indent=4)

    projects = [
        {
            'id': 1,
            'name': 'Project Alpha',
            'goals': 'Reforest the north hill',
            'timeline': '2025-01-01 to 2025-12-31',
            'team': ['manager', 'volunteer']
        },
        {
            'id': 2,
            'name': 'Project Beta',
            'goals': 'Create a green belt around the city',
            'timeline': '2025-03-01 to 2026-03-01',
            'team': ['manager']
        }
    ]

    with open(os.path.join(DATA_DIR, 'projects.json'), 'w') as f:
        json.dump(projects, f, indent=4)

    print("Sample data created successfully.")

if __name__ == '__main__':
    create_sample_data()
