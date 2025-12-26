from flask import Flask
from src.extensions import db

from src.models.admin import Admin
from src.models.announcement import Announcement
from src.models.assignment import Assignment
from src.models.assignment_submission import AssignmentSubmission
from src.models.attendance import Attendance
from src.models.student_teacher import StudentTeacher
from src.models.subject import Subject
from src.models.course import Course
from src.models.enrollment import Enrollment
from src.models.event import Event
from src.models.message import Message
from src.models.result import Result
from src.models.section import Section
from src.models.student import Student
from src.models.teacher import Teacher

from src.routes.student import student_bp
from src.routes.teacher import teacher_bp
from src.routes.section import section_bp


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'supersecretkey'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/student_management'

    db.init_app(app)

    app.register_blueprint(student_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(section_bp)  

    with app.app_context():
        db.create_all()
    return app