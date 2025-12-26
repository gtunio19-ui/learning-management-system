from src.extensions import db


class Result(db.Model):
    __tablename__ = 'results'
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    marks = db.Column(db.Numeric, nullable=False)
    grade = db.Column(db.String(150), nullable=False)
    exam_type = db.Column(db.Text, nullable=False)


    subject = db.relationship('Subject', backref=db.backref('results', lazy=True))
    student = db.relationship('Student', backref=db.backref('result', lazy=True))