from flask_sqlalchemy import SQLAlchemy
import uuid

db = SQLAlchemy()

class Introduction(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(100))
    summary = db.Column(db.Text)  
    ambitions = db.Column(db.Text)


class Education(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    degree = db.Column(db.String(100))
    institution = db.Column(db.String(100))
    year = db.Column(db.String(10))


class Certification(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(100))
    issuer = db.Column(db.String(100))
    year = db.Column(db.String(10))


class Project(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    role = db.Column(db.String(100))
    tech_used = db.Column(db.String(200))
    outcome = db.Column(db.Text)


class Skill(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(50))


class Experience(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    company = db.Column(db.String(100))
    position = db.Column(db.String(100))
    duration = db.Column(db.String(100))
    responsibilities = db.Column(db.Text)


class Testimonial(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(100))
    message = db.Column(db.Text)


class BlogArticle(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(100))
    url = db.Column(db.String(255))


class Achievement(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(100))
    description = db.Column(db.Text)


class Contact(db.Model):
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(100))
    linkedin = db.Column(db.String(100))
