from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from flask_login import (
    login_user,
    logout_user,
    login_required
)

from werkzeug.security import (
    check_password_hash
)

from models import (
    User
)

auth = Blueprint(
    "auth",
    __name__
)


@auth.route("/portal")
def portal_login():

    return render_template(
        "portal.html"
    )


@auth.route(
    "/login",
    methods=["POST"]
)
def login():

    username = request.form.get(
        "username"
    )

    password = request.form.get(
        "password"
    )

    user = User.query.filter_by(
        username=username
    ).first()

    if not user:
        flash(
            "Invalid username."
        )
        return redirect(
            url_for(
                "auth.portal_login"
            )
        )

    if not check_password_hash(
        user.password,
        password
    ):
        flash(
            "Invalid password."
        )
        return redirect(
            url_for(
                "auth.portal_login"
            )
        )

    login_user(user)

    roles = []

    for r in user.roles:
        roles.append(
            r.role.name
        )

    session["roles"] = roles

    if len(roles) == 1:

        if roles[0] == "admin":
            return redirect(
                "/admin/dashboard"
            )

        elif roles[0] == "lecturer":
            return redirect(
                "/lecturer/dashboard"
            )

        elif roles[0] == "student":
            return redirect(
                "/student/dashboard"
            )

    return redirect(
        "/choose-role"
    )


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    session.clear()

    return redirect(
        url_for(
            "auth.portal_login"
        )
    )