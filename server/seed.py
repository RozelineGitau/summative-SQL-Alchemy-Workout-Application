
from datetime import date

from app import app
from models import db, Workout, Exercise, WorkoutExercise


with app.app_context():

    # Clear existing records so running the seed file resets the data.
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create exercises.
    exercises = [
        Exercise(
            name="Push-ups",
            category="Strength",
            equipment_needed=False
        ),
        Exercise(
            name="Squats",
            category="Strength",
            equipment_needed=False
        ),
        Exercise(
            name="Bench Press",
            category="Weightlifting",
            equipment_needed=True
        ),
        Exercise(
            name="Treadmill Running",
            category="Cardio",
            equipment_needed=True
        ),
        Exercise(
            name="Plank",
            category="Core",
            equipment_needed=False
        )
    ]

    db.session.add_all(exercises)
    db.session.flush()

    # Create workouts.
    workout1 = Workout(
        date=date(2026, 12, 15),
        duration_minutes=45,
        notes="Upper body strength training"
    )

    workout2 = Workout(
        date=date(2026, 12, 16),
        duration_minutes=30,
        notes="Cardio and core training"
    )

    db.session.add_all([workout1, workout2])
    db.session.flush()

    # Associate exercises with workouts.
    workout_exercises = [
        WorkoutExercise(
            workout=workout1,
            exercise=exercises[0],
            reps=15,
            sets=3
        ),
        WorkoutExercise(
            workout=workout1,
            exercise=exercises[2],
            reps=10,
            sets=3
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=exercises[3],
            duration_seconds=1200
        ),
        WorkoutExercise(
            workout=workout2,
            exercise=exercises[4],
            duration_seconds=60
        )
    ]

    db.session.add_all(workout_exercises)
    db.session.commit()

    print("Database seeded successfully!")
    print(f"Exercises created: {Exercise.query.count()}")
    print(f"Workouts created: {Workout.query.count()}")
    print(f"Workout exercises created: {WorkoutExercise.query.count()}")
