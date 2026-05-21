from flask import Blueprint
from flask import render_template
from flask import session

from app.models.book import Book
from app.models.borrow import Borrow
from app.models.user import User
from app.models.author import Author
from app.models.category import Category


home_bp = Blueprint('home_bp', __name__)


@home_bp.route('/')
def home():

    role = session.get('role')

    # ADMIN DASHBOARD
    if role == 'admin':

        books_count = Book.query.count()
        users_count = User.query.count()
        borrows_count = Borrow.query.count()
        authors_count = Author.query.count()
        categories_count = Category.query.count()

        latest_borrows = Borrow.query.order_by(
            Borrow.id.desc()
        ).limit(5).all()

        return render_template(
            'home/admin_dashboard.html',
            books_count=books_count,
            users_count=users_count,
            borrows_count=borrows_count,
            authors_count=authors_count,
            categories_count=categories_count,
            latest_borrows=latest_borrows
        )

    # USER DASHBOARD
    if role == 'user':

        my_borrows = Borrow.query.filter_by(
            user_id=session['user_id']
        ).all()

        books = Book.query.limit(6).all()
        available_books_count = Book.query.filter(
         Book.quantity > 0
                ).count()

        return render_template(
            'home/user_dashboard.html',
            my_borrows=my_borrows,
            books=books,
            available_books_count=available_books_count
        )

    # GUEST
    return render_template(
        'home/guest_home.html'
    )