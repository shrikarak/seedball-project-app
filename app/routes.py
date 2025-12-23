from flask import Blueprint, render_template
from flask_login import login_required, current_user
from .models import Project

routes_bp = Blueprint('routes', __name__)

@routes_bp.route('/')
def index():
    return render_template('index.html')

@routes_bp.route('/dashboard')
@login_required
def dashboard():
    projects = Project.get_all()
    # a simple example of filtering projects for the current user
    user_projects = [p for p in projects if current_user.username in p.team]
    return render_template('dashboard.html', projects=user_projects, activities=[])
