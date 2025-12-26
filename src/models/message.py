from src.extensions import db


class Message(db.Model):
    __tablename__ = 'messages'
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.BigInteger, nullable=False)
    sender_type = db.Column(db.String(150), nullable=False)
    receiver_id = db.Column(db.BigInteger, nullable=False)
    receiver_type = db.Column(db.String(150), nullable=False)
    subject = db.Column(db.String(150), nullable=False)
    content = db.Column(db.Text, nullable=False)
    is_read = db.Column(db.Boolean, nullable=False)
    sent_at = db.Column(db.TIMESTAMP, nullable=False)
