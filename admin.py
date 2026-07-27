from models import Publication

import random

from models import (
    
    Payment
)

from werkzeug.utils import secure_filename
import os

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

from werkzeug.security import (
    generate_password_hash
)

from extensions import db

from models import (
    User,
    Role,
    UserRole,
    Admission,
    Program,
    LibraryBook,
    Notification,
    Publication,
    Setting
)

admin = Blueprint(
    "admin",
    __name__
)


# =====================================
# DASHBOARD
# =====================================

@admin.route("/admin/dashboard")
@login_required
def dashboard():

    total_users = User.query.count()

    total_students = (
        User.query.join(UserRole)
        .join(Role)
        .filter(Role.name == "student")
        .count()
    )

    total_lecturers = (
        User.query.join(UserRole)
        .join(Role)
        .filter(Role.name == "lecturer")
        .count()
    )

    total_admins = (
        User.query.join(UserRole)
        .join(Role)
        .filter(Role.name == "admin")
        .count()
    )

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_students=total_students,
        total_lecturers=total_lecturers,
        total_admins=total_admins
    )


# =====================================
# USERS
# =====================================

@admin.route("/admin/users")
@login_required
def users():

    users = User.query.all()

    return render_template(
        "admin/users.html",
        users=users
    )


@admin.route(
    "/admin/users/add",
    methods=["GET", "POST"]
)
@login_required
def add_user():

    if request.method == "POST":

        full_name = request.form.get(
            "full_name"
        )

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        roles = request.form.getlist(
            "roles"
        )

        existing = User.query.filter_by(
            username=username
        ).first()

        if existing:

            flash(
                "Username already exists."
            )

            return redirect(
                "/admin/users/add"
            )

        user = User(
            full_name=full_name,
            username=username,
            password=generate_password_hash(
                password
            )
        )

        db.session.add(user)
        db.session.commit()

        for role_name in roles:

            role = Role.query.filter_by(
                name=role_name
            ).first()

            if not role:

                role = Role(
                    name=role_name
                )

                db.session.add(role)
                db.session.commit()

            user_role = UserRole(
                user_id=user.id,
                role_id=role.id
            )

            db.session.add(
                user_role
            )

        db.session.commit()

        flash(
            "User created successfully."
        )

        return redirect(
            "/admin/users"
        )

    return render_template(
        "admin/add_user.html"
    )


@admin.route(
    "/admin/users/delete/<int:user_id>"
)
@login_required
def delete_user(user_id):

    user = User.query.get_or_404(
        user_id
    )

    if user.username == "ADMIN001":

        flash(
            "Main admin cannot be deleted."
        )

        return redirect(
            "/admin/users"
        )

    db.session.delete(user)
    db.session.commit()

    flash(
        "User deleted successfully."
    )

    return redirect(
        "/admin/users"
    )


@admin.route(
    "/admin/users/toggle/<int:user_id>"
)
@login_required
def toggle_user(user_id):

    user = User.query.get_or_404(
        user_id
    )

    if user.status == "Active":
        user.status = "Inactive"
    else:
        user.status = "Active"

    db.session.commit()

    flash(
        "User status updated."
    )

    return redirect(
        "/admin/users"
    )


# =====================================
# ADMISSIONS
# =====================================

@admin.route("/admin/admissions")
@login_required
def admissions():

    admissions = Admission.query.all()

    return render_template(
        "admin/admissions.html",
        admissions=admissions
    )


@admin.route(
    "/admin/admissions/approve/<int:admission_id>"
)
@login_required
def approve_admission(admission_id):

    admission = Admission.query.get_or_404(
        admission_id
    )

    if admission.status == "Approved":

        flash(
            "Application already approved."
        )

        return redirect(
            "/admin/admissions"
        )

    username = (
        "STD" +
        str(random.randint(1000, 9999))
    )

    password = "student123"

    student = User(
        full_name=admission.full_name,
        username=username,
        password=generate_password_hash(
            password
        )
    )

    db.session.add(student)
    db.session.commit()

    role = Role.query.filter_by(
        name="student"
    ).first()

    if not role:

        role = Role(
            name="student"
        )

        db.session.add(role)
        db.session.commit()

    user_role = UserRole(
        user_id=student.id,
        role_id=role.id
    )

    db.session.add(user_role)

    admission.status = "Approved"
    admission.username = username
    admission.password = password


    db.session.commit()

    flash(
        f"Student account created: {username}"
    )

    return redirect(
        "/admin/admissions"
    )


@admin.route(
    "/admin/admissions/reject/<int:admission_id>"
)
@login_required
def reject_admission(admission_id):

    admission = Admission.query.get_or_404(
        admission_id
    )

    admission.status = "Rejected"

    db.session.commit()

    flash(
        "Application rejected."
    )

    return redirect(
        "/admin/admissions"
    )

# =====================================
# PROGRAMS
# =====================================

@admin.route("/admin/programs")
@login_required
def programs():

    programs = Program.query.all()

    return render_template(
        "admin/programs.html",
        programs=programs
    )


@admin.route(
    "/admin/programs/add",
    methods=["GET", "POST"]
)
@login_required
def add_program():

    if request.method == "POST":

        program = Program(
            name=request.form.get(
                "name"
            ),
            description=request.form.get(
                "description"
            )
        )

        db.session.add(program)
        db.session.commit()

        flash(
            "Program added successfully."
        )

        return redirect(
            "/admin/programs"
        )

    return render_template(
        "admin/add_program.html"
    )
@admin.route("/admin/programmes")
@login_required
def programmes_redirect():

    return redirect(
        "/admin/programs"
    )
@admin.route("/admin/libary")
@login_required
def libary_redirect():

    return redirect(
        "/admin/library"
    )        
@admin.route(
    "/admin/programs/delete/<int:program_id>"
)
@login_required
def delete_program(program_id):

    program = Program.query.get_or_404(
        program_id
    )

    db.session.delete(program)
    db.session.commit()

    flash(
        "Program deleted successfully."
    )

    return redirect(
        "/admin/programs"
    )


@admin.route(
    "/admin/programs/toggle/<int:program_id>"
)
@login_required
def toggle_program(program_id):

    program = Program.query.get_or_404(
        program_id
    )

    if program.status == "Active":
        program.status = "Inactive"
    else:
        program.status = "Active"

    db.session.commit()

    flash(
        "Program status updated."
    )

    return redirect(
        "/admin/programs"
    )    
# =====================================
# LIBRARY
# =====================================

@admin.route("/admin/library")
@login_required
def library():

    books = LibraryBook.query.all()

    return render_template(
        "admin/library.html",
        books=books
    )


@admin.route(
    "/admin/library/add",
    methods=["GET", "POST"]
)
@login_required
def add_book():

    if request.method == "POST":

        pdf = request.files.get(
            "pdf_file"
        )

        filename = None

        if pdf and pdf.filename != "":

            filename = secure_filename(
                pdf.filename
            )

            pdf.save(
                os.path.join(
                    "static",
                    "uploads",
                    "books",
                    filename
                )
            )

        book = LibraryBook(
            title=request.form.get(
                "title"
            ),
            author=request.form.get(
                "author"
            ),
            category=request.form.get(
                "category"
            ),
            description=request.form.get(
                "description"
            ),
            pdf_file=filename
        )

        db.session.add(book)
        db.session.commit()

        flash(
            "Book added successfully."
        )

        return redirect(
            "/admin/library"
        )

    return render_template(
        "admin/add_book.html"
    )


@admin.route(
    "/admin/library/delete/<int:book_id>"
)
@login_required
def delete_book(book_id):

    book = LibraryBook.query.get_or_404(
        book_id
    )

    db.session.delete(book)
    db.session.commit()

    flash(
        "Book deleted successfully."
    )

    return redirect(
        "/admin/library"
    )


@admin.route(
    "/admin/library/toggle/<int:book_id>"
)
@login_required
def toggle_book(book_id):

    book = LibraryBook.query.get_or_404(
        book_id
    )

    if book.status == "Available":
        book.status = "Unavailable"
    else:
        book.status = "Available"

    db.session.commit()

    flash(
        "Book status updated."
    )

    return redirect(
        "/admin/library"
    )


@admin.route(
    "/admin/library/edit/<int:book_id>",
    methods=["GET", "POST"]
)
@login_required
def edit_book(book_id):

    book = LibraryBook.query.get_or_404(
        book_id
    )

    if request.method == "POST":

        book.title = request.form.get(
            "title"
        )

        book.author = request.form.get(
            "author"
        )

        book.category = request.form.get(
            "category"
        )

        book.description = request.form.get(
            "description"
        )

        db.session.commit()

        flash(
            "Book updated successfully."
        )

        return redirect(
            "/admin/library"
        )

    return render_template(
        "admin/edit_book.html",
        book=book
    )

@admin.route("/admin/payments")
@login_required
def payments():

    payments = Payment.query.all()

    return render_template(
        "admin/payments.html",
        payments=payments
    )

@admin.route(
    "/admin/payments/approve/<int:payment_id>"
)
@login_required
def approve_payment(payment_id):

    payment = Payment.query.get_or_404(
        payment_id
    )

    payment.status = "Approved"

    db.session.commit()

    flash(
        "Payment approved."
    )

    return redirect(
        "/admin/payments"
    )  

@admin.route(
    "/admin/payments/reject/<int:payment_id>"
)
@login_required
def reject_payment(payment_id):

    payment = Payment.query.get_or_404(
        payment_id
    )

    payment.status = "Rejected"

    db.session.commit()

    flash(
        "Payment rejected."
    )

    return redirect(
        "/admin/payments"
    )      

@admin.route("/admin/students")
@login_required
def students():

    students = User.query.join(
        UserRole
    ).join(
        Role
    ).filter(
        Role.name == "student"
    ).all()

    return render_template(
        "admin/students.html",
        students=students
    )

@admin.route("/admin/lecturers")
@login_required
def lecturers():

    lecturers = User.query.join(
        UserRole
    ).join(
        Role
    ).filter(
        Role.name == "lecturer"
    ).all()

    return render_template(
        "admin/lecturers.html",
        lecturers=lecturers
    )    

@admin.route("/admin/administrators")
@login_required
def administrators():

    administrators = User.query.join(
        UserRole
    ).join(
        Role
    ).filter(
        Role.name == "admin"
    ).all()

    return render_template(
        "admin/administrators.html",
        administrators=administrators
    )    

@admin.route("/admin/publications")
@login_required
def publications():

    publications = Publication.query.all()

    return render_template(
        "admin/publications.html",
        publications=publications
    )    

@admin.route(
    "/admin/publications/add",
    methods=["GET", "POST"]
)
@login_required
def add_publication():

    if request.method == "POST":

        pdf = request.files.get(
            "pdf_file"
        )

        filename = None

        if pdf and pdf.filename != "":

            filename = secure_filename(
                pdf.filename
            )

            pdf.save(
                os.path.join(
                    "static",
                    "uploads",
                    "publications",
                    filename
                )
            )

        publication = Publication(
            title=request.form.get(
                "title"
            ),
            description=request.form.get(
                "description"
            ),
            pdf_file=filename
        )

        db.session.add(
            publication
        )

        db.session.commit()

        flash(
            "Publication added successfully."
        )

        return redirect(
            "/admin/publications"
        )

    return render_template(
        "admin/add_publication.html"
    )    

@admin.route("/admin/reports")
@login_required
def reports():

    total_users = User.query.count()
    total_students = User.query.join(
        UserRole
    ).join(
        Role
    ).filter(
        Role.name == "student"
    ).count()

    total_lecturers = User.query.join(
        UserRole
    ).join(
        Role
    ).filter(
        Role.name == "lecturer"
    ).count()

    total_admissions = Admission.query.count()
    total_programs = Program.query.count()
    total_books = LibraryBook.query.count()
    total_publications = Publication.query.count()

    return render_template(
        "admin/reports.html",
        total_users=total_users,
        total_students=total_students,
        total_lecturers=total_lecturers,
        total_admissions=total_admissions,
        total_programs=total_programs,
        total_books=total_books,
        total_publications=total_publications
    )  

@admin.route(
    "/admin/settings",
    methods=["GET","POST"]
)
@login_required
def settings():

    setting = Setting.query.first()

    if not setting:

        setting = Setting()

        db.session.add(
            setting
        )

        db.session.commit()

    if request.method == "POST":

        setting.institute_name = request.form.get(
            "institute_name"
        )

        setting.email = request.form.get(
            "email"
        )

        setting.phone = request.form.get(
            "phone"
        )

        setting.address = request.form.get(
            "address"
        )

        setting.facebook = request.form.get(
            "facebook"
        )

        setting.instagram = request.form.get(
            "instagram"
        )

        setting.youtube = request.form.get(
            "youtube"
        )

        db.session.commit()

        flash(
            "Settings updated."
        )

        return redirect(
            "/admin/settings"
        )

    return render_template(
        "admin/settings.html",
        setting=setting
    )      