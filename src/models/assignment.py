from src.extensions import db

class Assignment(db.Model):
    __tablename__ = 'assignments'
    id = db.Column(db.BigInteger, primary_key=True,autoincrement=True)
    name = db.Column(db.String(150), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    discription = db.Column(db.Text, nullable=False)
    total_marks = db.Column(db.Numeric, nullable=False)

    student = db.relationship("Student", backref="assignments",lazy=True)
    subject = db.relationship("Subject", backref="subject_assignments", lazy=True)