Workout Tracker API

Project Description

The Workout Tracker API is a Flask backend application that allows users to register, log in and manage their personal workout records.

The API uses JWT authentication to protect private routes and SQLite to store user and workout information.

 Features

- User registration and login.
- Password hashing for security.
- JWT authentication.
- Create workout records.
- View all personal workouts.
- View a single workout.
- Update workout records.
- Delete workout records.
- User access protection so users cannot access other users' workouts.
- Database migrations using Flask-Migrate.

 Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Flask-Migrate
- Flask-Bcrypt
- Flask-JWT-Extended
- SQLAlchemy-Serializer

 Project Structure

```text
workout-tracker-api/
│
├── app.py
├── models.py
├── seed.py
├── requirements.txt
├── README.md
├── .gitignore
├── migrations/
├── instance/
└── venv/
```

 Installation

 1. Clone the repository

```bash
git clone https://github.com/salmaelyas150-create/workout-tracker-api.git
cd workout-tracker-api
```

 2. Create a virtual environment

```bash
python3 -m venv venv
```

 3. Activate the virtual environment

```bash
source venv/bin/activate
```

 4. Install dependencies

```bash
pip install -r requirements.txt
```

 Database Setup

Run the database migrations:

```bash
flask --app app db upgrade
```

To add sample users and workouts, run:

```bash
python seed.py
```

Note: The seed script resets the existing sample users and workouts. Use it only when you want to recreate the sample data.

 Running the Application

Start the Flask server:

```bash
python app.py
```

The application runs at:

```text
http://127.0.0.1:5000
```

 API Endpoints

 Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/signup` | Register a new user |
| POST | `/login` | Log in and receive an access token |
