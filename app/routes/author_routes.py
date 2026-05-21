from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from app.repositories.author_repository import AuthorRepository

author_bp = Blueprint('author_bp', __name__)



# INDEX

@author_bp.route('/authors')
def get_authors():

    authors = AuthorRepository.get_all()

    return render_template(
        'authors/index.html',
        authors=authors
    )



# CREATE

@author_bp.route('/authors/create', methods=['GET', 'POST'])
def create_author():

    if request.method == 'POST':

        data = request.form

        AuthorRepository.create(data)

        return redirect(
            url_for('author_bp.get_authors')
        )

    return render_template(
        'authors/create.html'
    )


# SHOW

@author_bp.route('/authors/<int:author_id>')
def show_author(author_id):

    author = AuthorRepository.get_by_id(author_id)

    if not author:

        return render_template(
            '404.html'
        ), 404

    return render_template(
        'authors/show.html',
        author=author
    )


# EDIT

@author_bp.route('/authors/<int:author_id>/edit', methods=['GET', 'POST'])
def edit_author(author_id):

    author = AuthorRepository.get_by_id(author_id)

    if not author:

        return render_template(
            '404.html'
        ), 404

    if request.method == 'POST':

        data = request.form

        AuthorRepository.update(author, data)

        return redirect(
            url_for('author_bp.get_authors')
        )

    return render_template(
        'authors/edit.html',
        author=author
    )


# DELETE
@author_bp.route('/authors/<int:author_id>/delete', methods=['POST'])
def delete_author(author_id):

    author = AuthorRepository.get_by_id(author_id)

    if author:

        AuthorRepository.delete(author)

    return redirect(
        url_for('author_bp.get_authors')
    )