from functools import wraps
from flask import abort
from flask_login import (
    login_required,
    current_user
)
from extensions import db
from werkzeug.security import (
    generate_password_hash
)

from models import (
    User,
    Role,
    UserRole,
    Publication
)


from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    flash
)
from flask_login import login_required

lecturer = Blueprint(
    "lecturer",
    __name__
)


def lecturer_required(view):
    @wraps(view)
    @lecturer_required
    def wrapped(*args, **kwargs):
        if "lecturer" not in current_user.role_names:
            abort(403)
        return view(*args, **kwargs)

    return wrapped


@lecturer.route(
    "/lecturer/dashboard"
)
@lecturer_required
def dashboard():

    students = (
        User.query
        .join(UserRole)
        .join(Role)
        .filter(
            Role.name == "student"
        )
        .count()
    )

    publications = (
        Publication.query.count()
    )

    lecturers = (
        User.query
        .join(UserRole)
        .join(Role)
        .filter(
            Role.name == "lecturer"
        )
        .count()
    )

    return render_template(
        "lecturer/dashboard.html",
        students=students,
        publications=publications,
        lecturers=lecturers
    )

@lecturer.route("/lecturer/profile")
@lecturer_required
def profile():

    return render_template(
        "lecturer/profile.html"
    )    

@lecturer.route("/lecturer/students")
@lecturer_required
def students():

    students = (
        User.query
        .join(UserRole)
        .join(Role)
        .filter(
            Role.name == "student"
        )
        .all()
    )

    return render_template(
        "lecturer/students.html",
        students=students
    )    

@lecturer.route("/lecturer/publications")
@lecturer_required
def publications():

    publications = Publication.query.all()

    return render_template(
        "lecturer/publications.html",
        publications=publications
    )    

@lecturer.route("/lecturer/messages")
@lecturer_required
def messages():

    return render_template(
        "lecturer/messages.html"
    )    

@lecturer.route(
    "/lecturer/settings",
    methods=["GET", "POST"]
)
@lecturer_required
def settings():

    user = current_user

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        if username:
            user.username = username

        if password:
            user.password = generate_password_hash(
                password
            )

        db.session.commit()

        flash(
            "Settings updated."
        )

        return redirect(
            "/lecturer/settings"
        )

    return render_template(
        "lecturer/settings.html",
        user=user
    )    