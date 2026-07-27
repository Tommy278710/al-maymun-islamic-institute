from extensions import db
from flask_login import UserMixin


# =====================================
# USERS
# =====================================

class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="Active"
    )

    roles = db.relationship(
        "UserRole",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    @property
    def role_names(self):
        return [
            user_role.role.name
            for user_role in self.roles
        ]


# =====================================
# ROLES
# =====================================

class Role(db.Model):
    __tablename__ = "roles"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )


# =====================================
# USER ROLES
# =====================================

class UserRole(db.Model):
    __tablename__ = "user_roles"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    role_id = db.Column(
        db.Integer,
        db.ForeignKey("roles.id"),
        nullable=False
    )

    role = db.relationship(
        "Role",
        backref="user_roles"
    )
# =====================================
# ADMISSIONS
# =====================================

class Admission(db.Model):
    __tablename__ = "admissions"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        nullable=False
    )

    phone = db.Column(
        db.String(50),
        nullable=False
    )

    programme = db.Column(
        db.String(100),
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="Pending"
    )   

    username = db.Column(
    db.String(100)
    )

    password = db.Column(
    db.String(100)
    )
# =====================================
# PROGRAMS
# =====================================

class Program(db.Model):
    __tablename__ = "programs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(150),
        nullable=False,
        unique=True
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    image = db.Column(
        db.String(255),
        nullable=True
    )

    status = db.Column(
        db.String(20),
        default="Active"
    )     

# =====================================
# LIBRARY
# =====================================
class LibraryBook(db.Model):
    __tablename__ = "library_books"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    author = db.Column(
        db.String(150),
        nullable=False
    )

    category = db.Column(
        db.String(100)
    )

    description = db.Column(
        db.Text
    )

    pdf_file = db.Column(
        db.String(255)
    )

    status = db.Column(
        db.String(20),
        default="Available"
    )


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        nullable=False
    )

    amount = db.Column(
        db.Float,
        default=30
    )

    currency = db.Column(
        db.String(10),
        default="USD"
    )

    payment_method = db.Column(
        db.String(50)
    )

    reference = db.Column(
        db.String(100)
    )

    status = db.Column(
        db.String(20),
        default="Pending"
    )


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    message = db.Column(
        db.Text,
        nullable=False
    )

    status = db.Column(
        db.String(20),
        default="Unread"
    )

    created_at = db.Column(
        db.DateTime,
        default=db.func.now()
    )

class Publication(db.Model):
    __tablename__ = "publications"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    description = db.Column(
        db.Text
    )

    pdf_file = db.Column(
        db.String(255)
    )

    status = db.Column(
        db.String(20),
        default="Published"
    )

class Setting(db.Model):
    __tablename__ = "settings"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    institute_name = db.Column(
        db.String(200)
    )

    email = db.Column(
        db.String(200)
    )

    phone = db.Column(
        db.String(100)
    )

    address = db.Column(
        db.Text
    )

    facebook = db.Column(
        db.String(255)
    )

    instagram = db.Column(
        db.String(255)
    )

    youtube = db.Column(
        db.String(255)
    )    

    profile_image = db.Column(
    db.String(200),
    default="default-avatar.png"
)

dark_mode = db.Column(
    db.Boolean,
    default=False
)

email_notifications = db.Column(
    db.Boolean,
    default=True
)