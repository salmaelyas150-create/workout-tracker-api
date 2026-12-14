
from app import app
from models import db, User, Workout
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

with app.app_context():

    db.create_all()

    Workout.query.delete()
    User.query.delete()

    user1 = User(
        username="salma",
        password_hash=bcrypt.generate_password_hash("password123").decode("utf-8")
    )

    user2 = User(
        username="student",
        password_hash=bcrypt.generate_password_hash("student123").decode("utf-8")
    )

    db.session.add_all([user1, user2])
    db.session.commit()

    workout1 = Workout(
        date="2026-12-10",
        duration_minutes=30,
        notes="Morning running",
        user_id=user1.id
    )

    workout2 = Workout(
        date="2026-12-11",
        duration_minutes=45,
        notes="Gym workout",
        user_id=user1.id
    )

    workout3 = Workout(
        date="2026-12-12",
        duration_minutes=20,
        notes="Evening walking",
        user_id=user2.id
    )

    db.session.add_all([workout1, workout2, workout3])
    db.session.commit()

    print("Database seeded successfully!")
