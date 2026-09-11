from . import db
from flask_login import UserMixin
from datetime import datetime

# How SQLAlchemy Names Tables by Default?
# If we do not explicitly name a table, Flask-SQLAlchemy automatically generates one based on your Python class name using a snake_case converter.
#   - class User(db.Model) becomes the table user.

# If we want to enforce a specific case, we can override this behavior using the __tablename__ property inside class:
# class Workout(db.Model):
#     __tablename__ = 'WORKOUTS'  # Force uppercase table name
#     id = db.Column(db.Integer, primary_key=True)


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))
    name = db.Column(db.String(100))
    workouts = db.relationship('Workout', backref='author', lazy=True)

    # db.relationship('Workout', backref='author'): 
    # This is a high-level helper. It doesn't create a column in the database, but it allows you to access related data easily in Python.
    # user.workouts: Returns a list of all workout objects belonging to that.
    # user.workout.author: Returns the single user object who created that specific workout.

class Workout(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    pushups = db.Column(db.Integer, nullable=False)
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    comment = db.Column(db.String(1000))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

