from src.extensions import db


class Event(db.Model):
    __tablename__ = 'events'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    event_date = db.Column(db.Date, nullable=False)
    event_time = db.Column(db.Time, nullable=False)
    event_type = db.Column(db.String(150), nullable=False)
    related_to_id = db.Column(db.BigInteger, nullable=False)
    created_by = db.Column(db.BigInteger, nullable=False)
    created_by_type = db.Column(db.String(150), nullable=False)
    created_at = db.Column(db.TIMESTAMP, nullable=False)