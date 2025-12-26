from src.extensions import db


class AssignmentSubmission(db.Model):
    __tablename__ = 'assignment_submission'
    id = db.Column(db.Integer, primary_key=True)
    assignment_id = db.Column(db.Integer, nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    submission_text = db.Column(db.Text, nullable=False)
    submission_file = db.Column(db.String(200), nullable=False)
    submitted_at = db.Column(db.TIMESTAMP, nullable=False)
    grade = db.Column(db.Numeric, nullable=False)
    feedback = db.Column(db.Text, nullable=False)


    student = db.relationship('Student', backref=db.backref('assignment_submissions', lazy=True))
    