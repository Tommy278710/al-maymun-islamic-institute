import os


class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY")

    if not SECRET_KEY:
        raise RuntimeError("Set SECRET_KEY in the environment before starting the application.")

    BASE_DIR = os.path.abspath(
        os.path.dirname(__file__)
    )

    INSTANCE_FOLDER = os.path.join(
        BASE_DIR,
        "instance"
    )

    os.makedirs(
        INSTANCE_FOLDER,
        exist_ok=True
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" +
        os.path.join(
            INSTANCE_FOLDER,
            "app.db"
        )
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False