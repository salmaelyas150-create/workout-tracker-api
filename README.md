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
- Pagination when viewing workout records.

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

workout-tracker-api/
│
├── app.py
├── models.py
├── seed.py
├── requirements.txt
├── README.md
├── .gitignore
└── migrations/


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

 Environment Setup

Create a `.env` file in the project folder and add your own secret key:

```text
JWT_SECRET_KEY=your-own-long-random-secret
```

Do not upload your `.env` file to GitHub.

 Database Setup

Run the database migrations:

```bash
flask --app app db upgrade
```

To add sample users and workouts, run:

```bash
python seed.py
```

**Note:** The seed script resets the existing sample users and workouts. Use it only when you want to recreate the sample data.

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
| GET | `/me` | View the logged-in user's details |

 Workout Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | View all personal workouts |
| POST | `/workouts` | Create a new workout |
| GET | `/workouts/<id>` | View a single workout |
| PATCH | `/workouts/<id>` | Update a workout |
| DELETE | `/workouts/<id>` | Delete a workout |

 Authentication

Protected endpoints require a JWT access token.

After logging in through `/login`, copy the access token returned by the API.

Include the token in the Authorization header:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Users can only access and manage their own workout records.

Pagination

The `GET /workouts` endpoint supports pagination.


- `page`: The page number.
- `per_page`: The number of workouts displayed per page.

The API returns workout records belonging to the authenticated user.

 Security

- Passwords are hashed using Flask-Bcrypt.
- JWT authentication protects private endpoints.
- Users cannot access or modify workouts belonging to other users.
- Secret keys are stored in environment variables.

Author

Workout Tracker API - Flask Backend Project.

