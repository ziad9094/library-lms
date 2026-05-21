from datetime import datetime

from app.extensions import db

from app.models.borrow import Borrow
from app.models.book import Book


class BorrowRepository:

    @staticmethod
    def get_all():

        return Borrow.query.all()

    @staticmethod
    def get_by_user_id(user_id):

        return Borrow.query.filter_by(
            user_id=user_id
        ).all()

    @staticmethod
    def create(data):

        book = Book.query.get(
            data['book_id']
        )

        if not book:

            return None, "Book not found"

        if book.quantity <= 0:

            return None, "Book not available"

        existing_borrow = Borrow.query.filter_by(
            user_id=data['user_id'],
            book_id=data['book_id'],
            status='borrowed'
        ).first()

        if existing_borrow:

            return None, "You already borrowed this book"

        borrow = Borrow(
            user_id=data['user_id'],
            book_id=data['book_id'],
            status='borrowed'
        )

        book.quantity -= 1

        db.session.add(borrow)

        db.session.commit()

        return borrow, None

    @staticmethod
    def return_book(borrow):

        book = Book.query.get(
            borrow.book_id
        )

        borrow.status = 'returned'

        borrow.return_date = datetime.utcnow()

        book.quantity += 1

        db.session.commit()

        return borrow