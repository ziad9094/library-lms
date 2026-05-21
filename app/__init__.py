from flask import Flask

from app.extensions import db
from app.extensions import migrate

from app.routes.user_routes import user_bp
from app.routes.author_routes import author_bp
from app.routes.category_routes import category_bp
from app.routes.book_routes import book_bp
from app.routes.borrow_routes import borrow_bp
from app.routes.home_routes import home_bp



def create_app():

    app = Flask(__name__)

    app.config.from_object('app.config.Config')

    app.secret_key = app.config['SECRET_KEY']

    db.init_app(app)

    migrate.init_app(app, db)

    from app.models.user import User
    from app.models.author import Author
    from app.models.category import Category
    from app.models.book import Book
    from app.models.borrow import Borrow

    app.register_blueprint(user_bp)
    app.register_blueprint(author_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(book_bp)
    app.register_blueprint(borrow_bp)
    app.register_blueprint(home_bp)


    return app