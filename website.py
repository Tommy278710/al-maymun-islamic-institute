
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    flash
)

from extensions import db

from models import (
    Admission,
    Program,
    Publication
)

website = Blueprint(
    "website",
    __name__
)


@website.route("/")
def home():

    return render_template(
        "home.html"
    )


@website.route("/about")
def about():

    return render_template(
        "about.html"
    )


@website.route("/programs")
def programs():

    programs = Program.query.filter_by(
        status="Active"
    ).all()

    return render_template(
        "programs.html",
        programs=programs
    )




@website.route("/library")
def library():

    return render_template(
        "library.html"
    )
@website.route("/publications")
def publications():

    publications = Publication.query.filter_by(
        status="Available"
    ).all()

    return render_template(
        "publications.html",
        publications=publications
    )


@website.route("/admissions")
def admissions():

    return render_template(
        "admissions.html"
    )


@website.route("/contact")
def contact():

    return render_template(
        "contact.html"
    )


@website.route(
    "/apply",
    methods=["GET", "POST"]
)
def apply():

    if request.method == "POST":

        admission = Admission(
            full_name=request.form.get(
                "full_name"
            ),
            email=request.form.get(
                "email"
            ),
            phone=request.form.get(
                "phone"
            ),
            programme=request.form.get(
                "programme"
            )
        )

        db.session.add(
            admission
        )

        db.session.commit()

        flash(
            "Application submitted successfully."
        )

        return redirect(
            "/apply"
        )

    programs = Program.query.filter_by(
        status="Active"
    ).all()

    return render_template(
        "apply.html",
        programs=programs
    )

