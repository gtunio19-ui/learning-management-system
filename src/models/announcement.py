from src.extensions import db


class Announcement(db.Model):
    __tablename__ = 'announcements'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    posted_by = db.Column(db.BigInteger, nullable=False)
    user_type = db.Column(db.String(150), nullable=False)
    target_audience = db.Column(db.String(150), nullable=False)
    section_name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.TIMESTAMP, nullable=False)
