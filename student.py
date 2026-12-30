from functools import wraps
from flask import abort
from models import Notification
from flask_login import current_user
from extensions import db
from werkzeug.security import generate_password_hash  


from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    flash
)

from flask_login import (
    login_required
)

student = Blueprint(
    "student",
    __name__
)


def student_required(view):
    @wraps(view)
    @student_required
    def wrapped(*args, **kwargs):
        if "student" not in current_user.role_names:
            abort(403)
        return view(*args, **kwargs)

    return wrapped


@student.route(
    "/student/dashboard"
)
@student_required
def dashboard():

    return render_template(
        "student/dashboard.html"
    )


@student.route(
    "/student/profile"
)
@student_required
def profile():

    return render_template(
        "student/profile.html"
    )


@student.route(
    "/student/payments"
)
@student_required
def payments():

    return render_template(
        "student/payments.html"
    )


@student.route(
    "/student/library"
)
@student_required
def library():

    # Temporary check
    payment_status = "Pending"

    if payment_status != "Approved":

        return render_template(
            "student/library_locked.html"
        )

    return render_template(
        "student/library.html"
    )





@student.route(
    "/student/payments/pay"
)
@student_required
def make_payment():

    return render_template(
        "student/make_payment.html"
    )


@student.route(
    "/student/notifications"
)
@student_required
def notifications():

    notifications = (
        Notification.query
        .order_by(
            Notification.created_at.desc()
        )
        .all()
    )

    return render_template(
        "student/notifications.html",
        notifications=notifications
    )    
@student.route(
    "/student/settings",
    methods=["GET", "POST"]
)
@student_required
def settings():

    if request.method == "POST":

        current_user.email = request.form.get(
            "email"
        )

        current_user.phone = request.form.get(
            "phone"
        )

        current_user.dark_mode = (
            "dark_mode" in request.form
        )

        current_user.email_notifications = (
            "email_notifications" in request.form
        )

        db.session.commit()

        flash(
            "Settings updated successfully."
        )

        return redirect(
            "/student/settings"
        )

    return render_template(
        "student/settings.html"
    )

@student.route(
    "/student/change-username",
    methods=["POST"]
)
@student_required
def change_username():

    username = request.form.get(
        "username"
    )

    user = User.query.filter_by(
        username=username
    ).first()

    if user:
        flash(
            "Username already exists."
        )
        return redirect(
            "/student/settings"
        )

    current_user.username = username

    db.session.commit()

    flash(
        "Username updated successfully."
    )

    return redirect(
        "/student/settings"
    )    

@student.route(
    "/student/change-password",
    methods=["POST"]
)
@student_required
def change_password():

    old_password = request.form.get(
        "old_password"
    )

    new_password = request.form.get(
        "new_password"
    )

    if not check_password_hash(
        current_user.password,
        old_password
    ):

        flash(
            "Old password is incorrect."
        )

        return redirect(
            "/student/settings"
        )

    current_user.password = (
        generate_password_hash(
            new_password
        )
    )

    db.session.commit()

    flash(
        "Password updated successfully."
    )

    return redirect(
        "/student/settings"
    )    