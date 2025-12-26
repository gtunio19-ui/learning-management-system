from src.extensions import db

class StudentTeacher(db.Model):
    __tablename__ = 'student_teacher'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
   


    # student = db.relationship('Student', backref=db.backref('student_teachers', lazy=True))
    # teacher = db.relationship('Teacher', backref=db.backref('student_teacher', lazy=True))