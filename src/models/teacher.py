from src.extensions import db


class Teacher(db.Model):
    __tablename__ = 'teachers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), nullable=False)
    password = db.Column(db.String(150), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    section_name = db.Column(db.String(250), nullable=True)


    teacher = db.relationship('Student', secondary='student_teacher', backref='teachers', lazy=True)