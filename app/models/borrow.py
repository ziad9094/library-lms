from datetime import datetime

from app.extensions import db


class Borrow(db.Model):

    __tablename__ = 'borrows'

    id = db.Column(db.Integer, primary_key=True)

    borrow_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    return_date = db.Column(db.DateTime)

    status = db.Column(
        db.String(20),
        default='borrowed'
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey('books.id'),
        nullable=False
    )