from functools import wraps

from flask import session
from flask import redirect
from flask import url_for


# =========================
# LOGIN REQUIRED
# =========================
def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if 'user_id' not in session:

            return redirect(
                url_for('user_bp.login')
            )

        return func(*args, **kwargs)

    return wrapper


# =========================
# ADMIN REQUIRED
# =========================
def admin_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if session.get('role') != 'admin':

            return redirect(
                url_for('home_bp.home')
            )

        return func(*args, **kwargs)

    return wrapper