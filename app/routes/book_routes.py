# app/routes/book_routes.py

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from app.utils.decorators import login_required
from app.utils.decorators import admin_required

from app.repositories.book_repository import BookRepository
from app.repositories.author_repository import AuthorRepository
from app.repositories.category_repository import CategoryRepository


book_bp = Blueprint('book_bp', __name__)


@book_bp.route('/books')
@login_required
def get_books():

    search = request.args.get('search')

    if search:

        books = BookRepository.search(search)

    else:

        books = BookRepository.get_all()

    return render_template(
        'books/index.html',
        books=books
    )
# =========================
# CREATE
# =========================
@book_bp.route('/books/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_book():

    authors = AuthorRepository.get_all()
    categories = CategoryRepository.get_all()

    if request.method == 'POST':

        data = request.form

        BookRepository.create(data)

        return redirect(
            url_for('book_bp.get_books')
        )

    return render_template(
        'books/create.html',
        authors=authors,
        categories=categories
    )


# =========================
# SHOW
# =========================
@book_bp.route('/books/<int:book_id>')
@login_required
def show_book(book_id):

    book = BookRepository.get_by_id(book_id)

    if not book:

        return render_template(
            '404.html'
        ), 404

    return render_template(
        'books/show.html',
        book=book
    )


# =========================
# EDIT
# =========================
@book_bp.route('/books/<int:book_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_book(book_id):

    book = BookRepository.get_by_id(book_id)

    if not book:

        return render_template(
            '404.html'
        ), 404

    authors = AuthorRepository.get_all()
    categories = CategoryRepository.get_all()

    if request.method == 'POST':

        data = request.form

        BookRepository.update(book, data)

        return redirect(
            url_for('book_bp.get_books')
        )

    return render_template(
        'books/edit.html',
        book=book,
        authors=authors,
        categories=categories
    )


# =========================
# DELETE
# =========================
@book_bp.route('/books/<int:book_id>/delete', methods=['GET', 'POST'])
@login_required
@admin_required
def delete_book(book_id):

    book = BookRepository.get_by_id(book_id)

    if not book:

        return render_template(
            '404.html'
        ), 404

    # فتح صفحة التأكيد
    if request.method == 'GET':

        return render_template(
            'books/delete.html',
            book=book
        )

    # تنفيذ الحذف
    deleted = BookRepository.delete(book)

    if not deleted:

        return render_template(
            'books/show.html',
            book=book,
            error='Cannot delete book because it has borrow records'
        )

    return redirect(
        url_for('book_bp.get_books')
    )