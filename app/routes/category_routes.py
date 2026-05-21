# app/routes/category_routes.py

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from app.utils.decorators import login_required
from app.utils.decorators import admin_required

from app.repositories.category_repository import CategoryRepository


category_bp = Blueprint('category_bp', __name__)


# =========================
# INDEX
# ANY LOGGED USER
# =========================
@category_bp.route('/categories')
@login_required
def get_categories():

    categories = CategoryRepository.get_all()

    return render_template(
        'categories/index.html',
        categories=categories
    )


# =========================
# CREATE
# ADMIN ONLY
# =========================
@category_bp.route('/categories/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_category():

    if request.method == 'POST':

        data = request.form

        CategoryRepository.create(data)

        return redirect(
            url_for('category_bp.get_categories')
        )

    return render_template(
        'categories/create.html'
    )


# =========================
# SHOW
# ANY LOGGED USER
# =========================
@category_bp.route('/categories/<int:category_id>')
@login_required
def show_category(category_id):

    category = CategoryRepository.get_by_id(category_id)

    if not category:

        return render_template(
            '404.html'
        ), 404

    return render_template(
        'categories/show.html',
        category=category
    )


# =========================
# EDIT
# ADMIN ONLY
# =========================
@category_bp.route('/categories/<int:category_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_category(category_id):

    category = CategoryRepository.get_by_id(category_id)

    if not category:

        return render_template(
            '404.html'
        ), 404

    if request.method == 'POST':

        data = request.form

        CategoryRepository.update(category, data)

        return redirect(
            url_for('category_bp.get_categories')
        )

    return render_template(
        'categories/edit.html',
        category=category
    )


# =========================
# DELETE
# ADMIN ONLY
# =========================
@category_bp.route('/categories/<int:category_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_category(category_id):

    category = CategoryRepository.get_by_id(category_id)

    if category:

        CategoryRepository.delete(category)

    return redirect(
        url_for('category_bp.get_categories')
    )