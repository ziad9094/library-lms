class Config:

    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:root@db/library_lms"
    )

    SECRET_KEY = "my-secret-key"

    SQLALCHEMY_TRACK_MODIFICATIONS = False