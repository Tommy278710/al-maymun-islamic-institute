import os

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


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    print(app.url_map)
    app.run(debug=os.environ.get("FLASK_DEBUG", "False").lower() == "true")