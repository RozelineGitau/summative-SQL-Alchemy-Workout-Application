
import pytest
from app import app, db


@pytest.fixture
def client():
    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite://"
    )

    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_get_workouts(client):
    response = client.get("/workouts")
    assert response.status_code == 200
    assert response.get_json() == []


def test_get_exercises(client):
    response = client.get("/exercises")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_workout(client):
    response = client.post(
        "/workouts",
        json={
            "date": "2026-12-16",
            "duration_minutes": 40,
            "notes": "Test workout"
        }
    )

    assert response.status_code == 201
    assert response.get_json()["duration_minutes"] == 40


def test_reject_invalid_workout_duration(client):
    response = client.post(
        "/workouts",
        json={
            "date": "2026-12-16",
            "duration_minutes": 0
        }
    )

    assert response.status_code == 400


def test_create_exercise(client):
    response = client.post(
        "/exercises",
        json={
            "name": "Deadlift",
            "category": "Strength",
            "equipment_needed": True
        }
    )

    assert response.status_code == 201
    assert response.get_json()["name"] == "Deadlift"


def test_delete_workout(client):
    created = client.post(
        "/workouts",
        json={
            "date": "2026-12-16",
            "duration_minutes": 30
        }
    )

    workout_id = created.get_json()["id"]

    response = client.delete(f"/workouts/{workout_id}")
    assert response.status_code == 204

    missing = client.get(f"/workouts/{workout_id}")
    assert missing.status_code == 404
