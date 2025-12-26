from src.extensions import db

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True, nullable=False,autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    section_id = db.Column(db.Integer, db.ForeignKey('sections.id'), nullable=False)

    section = db.relationship("Section",backref="students",lazy=True)
    # student = db.relationship('StudentTeacher', secondary='student_teacher', backref=db.backref('students', lazy=True))

    