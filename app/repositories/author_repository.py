from app.extensions import db
from app.models.author import Author


class AuthorRepository:


    @staticmethod
    def get_all():

        return Author.query.all()


    @staticmethod
    def get_by_id(author_id):

        return Author.query.get(author_id)


    @staticmethod
    def create(data):

        author = Author(
            name=data['name'],
            country=data['country']
        )

        db.session.add(author)

        db.session.commit()

        return author


    @staticmethod
    def update(author, data):

        author.name = data['name']
        author.country = data['country']

        db.session.commit()

        return author


    @staticmethod
    def delete(author):

        db.session.delete(author)

        db.session.commit()