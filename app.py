import os

from dotenv import load_dotenv

load_dotenv()

from flask import Flask

from config import Config
from extensions import db, login_manager

from models import User

from website import website
from auth import auth
from admin import admin
from lecturer import lecturer
from student import student


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


app.register_blueprint(website)
app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(lecturer)
app.register_blueprint(student)


@app.cli.command("init-db")
def init_db():
    """Create database tables for a new installation."""
    with app.app_context():
        db.create_all()
    print("Database tables created.")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "False").lower() == "true",
    )