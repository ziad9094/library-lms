

from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session

from app.repositories.auth_repository import AuthRepository


user_bp = Blueprint('user_bp', __name__)


# =========================
# REGISTER
# =========================
@user_bp.route('/register', methods=['GET', 'POST'])
def register():

    error = None

    if request.method == 'POST':

        data = request.form

        user = AuthRepository.register(data)

   
        if not user:

            error = "Email already exists"

            return render_template(
                'auth/register.html',
                error=error
            )

    
        session['user_id'] = user.id
        session['role'] = user.role
        session['name'] = user.name

    
        return redirect(
            url_for('home_bp.home')
        )

    return render_template(
        'auth/register.html'
    )


# =========================
# LOGIN
# =========================
@user_bp.route('/login', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        data = request.form

        user = AuthRepository.login(
            data['email'],
            data['password']
        )

        if not user:

            error = "Invalid email or password"

            return render_template(
                'auth/login.html',
                error=error
            )


        session['user_id'] = user.id
        session['role'] = user.role
        session['name'] = user.name
       
        return redirect(
            url_for('home_bp.home')
        )

    return render_template(
        'auth/login.html'
    )


# =========================
# LOGOUT
# =========================
@user_bp.route('/logout', methods=['POST'])
def logout():

    session.clear()

    return redirect(
        url_for('user_bp.login')
    )
    