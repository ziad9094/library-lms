from app.extensions import db


class Book(db.Model):

    __tablename__ = 'books'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    publication_year = db.Column(
        db.Integer
    )

    quantity = db.Column(
        db.Integer,
        default=1
    )

    # =========================
    # BOOK IMAGE
    # =========================
    image = db.Column(
        db.String(255),
        nullable=True
    )

    # =========================
    # FOREIGN KEYS
    # =========================
    author_id = db.Column(
        db.Integer,
        db.ForeignKey('authors.id'),
        nullable=False
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey('categories.id'),
        nullable=False
    )

    # =========================
    # RELATIONSHIPS
    # =========================
    borrows = db.relationship(
        'Borrow',
        backref='book',
        lazy=True
    )