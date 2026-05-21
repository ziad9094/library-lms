from app.extensions import db

from app.models.book import Book
from app.models.borrow import Borrow


class BookRepository:

    @staticmethod
    def get_all():

        return Book.query.all()

    @staticmethod
    def get_by_id(book_id):

        return Book.query.get(book_id)

    @staticmethod
    def create(data):

        book = Book(

            title=data['title'],

            publication_year=data['publication_year'],

            quantity=data['quantity'],

            image=data['image'],

            author_id=data['author_id'],

            category_id=data['category_id']

        )

        db.session.add(book)

        db.session.commit()

        return book

    @staticmethod
    def search(search_text):

        return Book.query.filter(
            Book.title.ilike(f'%{search_text}%')
        ).all()

    @staticmethod
    def update(book, data):

        book.title = data['title']

        book.publication_year = data['publication_year']

        book.quantity = data['quantity']

        book.image = data['image']

        book.author_id = data['author_id']

        book.category_id = data['category_id']

        db.session.commit()

        return book

    @staticmethod
    def delete(book):

        borrows = Borrow.query.filter_by(
            book_id=book.id
        ).first()

        # لو الكتاب مرتبط باستعارات
        if borrows:

            return False

        db.session.delete(book)

        db.session.commit()

        return True