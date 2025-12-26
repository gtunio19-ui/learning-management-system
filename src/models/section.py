from src.extensions import db

class Section(db.Model):
    __tablename__ = 'sections'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    # student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=True)
    

    teacher = db.relationship("Teacher", backref="teachers", lazy=True)
    # student = db.relationship("Student", backref="students", lazy=True)
