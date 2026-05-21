import bcrypt

from app.extensions import db
from app.models.user import User


class AuthRepository:


    # REGISTER
  
    @staticmethod
    def register(data):

        # التأكد إن الإيميل مش موجود
        existing_user = User.query.filter_by(
            email=data['email']
        ).first()

        if existing_user:

            return None

        hashed_password = bcrypt.hashpw(
            data['password'].encode('utf-8'),
            bcrypt.gensalt()
        )

        user = User(
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            password=hashed_password.decode('utf-8'),
            role='user'
        )

        db.session.add(user)

        db.session.commit()

        return user


    
    # LOGIN

    @staticmethod
    def login(email, password):

        user = User.query.filter_by(
            email=email
        ).first()

        if not user:

            return None

        if bcrypt.checkpw(
            password.encode('utf-8'),
            user.password.encode('utf-8')
        ):

            return user

        return None