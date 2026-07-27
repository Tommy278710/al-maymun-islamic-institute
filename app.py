from flask import Flask

from config import Config
from extensions import db, login_manager

from models import User

from routes.website import website
from routes.auth import auth
from routes.admin import admin
from routes.lecturer import lecturer
from routes.student import student


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


app.register_blueprint(website)
app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(lecturer)
app.register_blueprint(student)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    print(app.url_map)
    app.run(debug=True)