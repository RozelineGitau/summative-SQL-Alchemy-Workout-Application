# Workout Application API

## Project Overview

The Workout Application API is a Flask REST API built with Flask-SQLAlchemy. It allows users to manage workouts, exercises, and the exercises associated with each workout.

## Technologies Used

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Pipenv

## Project Structure

```text
summative-SQL-Alchemy-Workout-Application/
│
├── README.md
│
└── server/
    ├── app.py
    ├── models.py
    ├── schemas.py
    ├── seed.py
    ├── Pipfile
    ├── Pipfile.lock
    └── migrations/
```

## Database Models

### Workout
- id
- date
- duration_minutes
- notes

### Exercise
- id
- name
- category
- equipment_needed

### WorkoutExercise
- id
- workout_id
- exercise_id
- reps
- sets
- duration_seconds

The WorkoutExercise model connects workouts and exercises through a many-to-many relationship.

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/RozelineGitau/summative-SQL-Alchemy-Workout-Application.git
cd summative-SQL-Alchemy-Workout-Application/server
```

2. Install dependencies:

```bash
pipenv install
```

3. Apply database migrations:

```bash
pipenv run flask --app app db upgrade
```

4. Seed the database:

```bash
pipenv run python seed.py
```

5. Start the Flask server:

```bash
pipenv run python app.py
```

The API runs at:

`http://127.0.0.1:5555`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | Retrieve all workouts |
| GET | `/workouts/<id>` | Retrieve one workout |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |
| GET | `/exercises` | Retrieve all exercises |
| GET | `/exercises/<id>` | Retrieve one exercise |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |

## Example Requests

### Create a workout

```json
{
  "date": "2026-12-16",
  "duration_minutes": 40,
  "notes": "Full body workout"
}
```

### Create an exercise

```json
{
  "name": "Deadlift",
  "category": "Strength",
  "equipment_needed": true
}
```

### Add an exercise to a workout

```json
{
  "reps": 12,
  "sets": 3
}
```

Alternatively, a timed exercise can use:

```json
{
  "duration_seconds": 60
}
```

## Validation

The API uses Marshmallow schemas and SQLAlchemy model constraints to validate incoming data.

Examples include:
- Workout duration must be greater than zero.
- Exercise names and categories cannot be empty.
- Exercise names must be unique.
- Repetitions, sets, and duration values must be positive.
- An exercise must have repetitions and sets together, or a duration.

## Testing

The API endpoints were tested using `curl`, including:
- Retrieving all and individual workouts.
- Retrieving all and individual exercises.
- Creating workouts and exercises.
- Associating exercises with workouts.
- Validating invalid workout data.
- Deleting records and checking 404 responses.

## Author

**Rozeline Gitau**

PT software engineering – Module 5 Summative Project