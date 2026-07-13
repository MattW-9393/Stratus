from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import date

# define databases

db = SQLAlchemy()

class User(UserMixin, db.Model):
    # Use UserMixin default Flask function - gets 4 default methods for login, and uses them with the 'users' table
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    entries = db.relationship('Entry', backref='user', lazy=True)

class Entry(db.Model):
    __tablename__ = 'entries'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    entry_date = db.Column(db.Date, nullable=False, default=date.today)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    mood = db.Column(db.Integer, nullable=False)
    stress = db.Column(db.Integer, nullable=False)
    well_rested = db.Column(db.Integer, nullable=False)

    # define multiple 'unique' columns per table. eg. 1 UID per table, 1 entry per unique date 
    __table_args__ = (
        db.UniqueConstraint('user_id', 'entry_date', name='uq_user_entry_date'),
    )