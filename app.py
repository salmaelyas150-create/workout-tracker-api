
import os
from dotenv import load_dotenv

from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)

from models import db, User, Workout

load_dotenv()

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///workout.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY")

if not app.config["JWT_SECRET_KEY"]:
    raise RuntimeError("JWT_SECRET_KEY is missing. Check your .env file.")

db.init_app(app)
migrate = Migrate(app, db)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)


@app.route("/")
def home():
    return jsonify({"message": "Welcome to Workout Tracker API"})


# USER REGISTRATION
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"error": "Username and password are required"}), 400

    username = data["username"].strip()

    if not username:
        return jsonify({"error": "Username cannot be empty"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "Username already exists"}), 409

    if len(data["password"]) < 6:
        return jsonify({"error": "Password must be at least 6 characters"}), 400

    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    user = User(
        username=username,
        password_hash=hashed_password
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully",
        "user": {
            "id": user.id,
            "username": user.username
        }
    }), 201


# USER LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"error": "Username and password are required"}), 400

    user = User.query.filter_by(
        username=data["username"].strip()
    ).first()

    if not user or not bcrypt.check_password_hash(
        user.password_hash, data["password"]
    ):
        return jsonify({"error": "Invalid username or password"}), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "username": user.username
        }
    }), 200


# CHECK LOGGED-IN USER
@app.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = int(get_jwt_identity())
    user = db.session.get(User, user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "id": user.id,
        "username": user.username
    }), 200


# GET ALL WORKOUTS WITH PAGINATION
@app.route("/workouts", methods=["GET"])
@jwt_required()
def get_workouts():
    user_id = int(get_jwt_identity())

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    if page < 1 or per_page < 1 or per_page > 50:
        return jsonify({"error": "Invalid pagination values"}), 400

    workouts = Workout.query.filter_by(
        user_id=user_id
    ).order_by(Workout.id.desc()).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    return jsonify({
        "workouts": [workout.to_dict() for workout in workouts.items],
        "total": workouts.total,
        "pages": workouts.pages,
        "page": page,
        "per_page": per_page
    }), 200


# CREATE WORKOUT
@app.route("/workouts", methods=["POST"])
@jwt_required()
def create_workout():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    date = data.get("date")
    duration = data.get("duration_minutes")
    notes = data.get("notes")

    if not date or duration is None or notes is None:
        return jsonify({
            "error": "Date, duration and notes are required"
        }), 400

    if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
        return jsonify({
            "error": "Duration must be a positive whole number"
        }), 400

    workout = Workout(
        date=date,
        duration_minutes=duration,
        notes=notes,
        user_id=int(get_jwt_identity())
    )

    db.session.add(workout)
    db.session.commit()

    return jsonify({
        "message": "Workout created successfully",
        "workout": workout.to_dict()
    }), 201


# GET ONE WORKOUT
@app.route("/workouts/<int:id>", methods=["GET"])
@jwt_required()
def get_workout(id):
    user_id = int(get_jwt_identity())

    workout = Workout.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    return jsonify(workout.to_dict()), 200


# UPDATE WORKOUT
@app.route("/workouts/<int:id>", methods=["PATCH"])
@jwt_required()
def update_workout(id):
    user_id = int(get_jwt_identity())

    workout = Workout.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    if "date" in data:
        if not isinstance(data["date"], str) or not data["date"].strip():
            return jsonify({"error": "Date must be a non-empty string"}), 400
        workout.date = data["date"]

    if "notes" in data:
        if not isinstance(data["notes"], str):
            return jsonify({"error": "Notes must be text"}), 400
        workout.notes = data["notes"]

    if "duration_minutes" in data:
        duration = data["duration_minutes"]

        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            return jsonify({"error": "Duration must be a positive whole number"}), 400

        workout.duration_minutes = duration

    db.session.commit()

    return jsonify({
        "message": "Workout updated successfully",
        "workout": workout.to_dict()
    }), 200


# DELETE WORKOUT
@app.route("/workouts/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_workout(id):
    user_id = int(get_jwt_identity())

    workout = Workout.query.filter_by(
        id=id,
        user_id=user_id
    ).first()

    if not workout:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)

