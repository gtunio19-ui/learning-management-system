from src.extensions import db

class Course(db.Model):
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(150), nullable=False)
    course_name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    credits = db.Column(db.BigInteger, nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    # created_id = db.Column(db.TIMESTAMP, db.ForeignKey('createds.id'), nullable=False)


    teacher = db.relationship('Teacher', backref=db.backref('courses', lazy=True))
