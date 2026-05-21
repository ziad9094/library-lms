# app/routes/borrow_routes.py

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session

from app.utils.decorators import login_required

from app.repositories.borrow_repository import BorrowRepository
from app.repositories.book_repository import BookRepository

from app.models.borrow import Borrow
from app.models.user import User


borrow_bp = Blueprint('borrow_bp', __name__)


# =========================
# INDEX
# ADMIN -> ALL BORROWS
# USER -> OWN BORROWS
# =========================
@borrow_bp.route('/borrows')
@login_required
def get_borrows():

    if session.get('role') == 'admin':

        borrows = BorrowRepository.get_all()

    else:

        borrows = BorrowRepository.get_by_user_id(
            session['user_id']
        )

    return render_template(
        'borrows/index.html',
        borrows=borrows
    )


# =========================
# CREATE BORROW
# USER ONLY
# =========================
@borrow_bp.route('/borrows/create', methods=['GET', 'POST'])
@login_required
def borrow_book():

    # منع الأدمن من الاستعارة
    if session.get('role') == 'admin':

        return redirect(
            url_for('borrow_bp.get_borrows')
        )

    user = User.query.get(
        session['user_id']
    )

    books = BookRepository.get_all()

    # الكتاب المختار من زرار الاستعارة
    selected_book_id = request.args.get('book_id')

    if request.method == 'POST':

        data = {
            'user_id': session['user_id'],
            'book_id': request.form.get('book_id')
        }

        borrow, error = BorrowRepository.create(data)

        if error:

            return render_template(
                'borrows/create.html',
                error=error,
                user=user,
                books=books,
                selected_book_id=selected_book_id
            )

        return redirect(
            url_for('borrow_bp.get_borrows')
        )

    return render_template(
        'borrows/create.html',
        user=user,
        books=books,
        selected_book_id=selected_book_id
    )


# =========================
# SHOW
# ADMIN -> ANY BORROW
# USER -> OWN BORROW ONLY
# =========================
@borrow_bp.route('/borrows/<int:borrow_id>')
@login_required
def show_borrow(borrow_id):

    borrow = Borrow.query.get(borrow_id)

    if not borrow:

        return render_template(
            '404.html'
        ), 404

    # المستخدم يشوف بوروز بتاعه فقط
    if session.get('role') != 'admin':

        if borrow.user_id != session.get('user_id'):

            return redirect(
                url_for('borrow_bp.get_borrows')
            )

    return render_template(
        'borrows/show.html',
        borrow=borrow
    )


# =========================
# RETURN BOOK
# ADMIN -> ANY BOOK
# USER -> OWN BOOK ONLY
# =========================
@borrow_bp.route('/borrows/<int:borrow_id>/return', methods=['POST'])
@login_required
def return_book(borrow_id):

    borrow = Borrow.query.get(borrow_id)

    if not borrow:

        return render_template(
            '404.html'
        ), 404

    # لو User يتأكد إنه كتابه
    if session.get('role') != 'admin':

        if borrow.user_id != session.get('user_id'):

            return redirect(
                url_for('home_bp.home')
            )

    BorrowRepository.return_book(borrow)

    return redirect(
        url_for('borrow_bp.get_borrows')
    )