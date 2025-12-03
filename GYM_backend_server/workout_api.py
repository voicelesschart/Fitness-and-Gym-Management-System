from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import workout_service as workout_srv


app = FastAPI(title="Workout Plans Management API")

# Enable CORS (so frontend or other APIs can connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root route
@app.get("/")
def root():
    return {"message": "Workout Plans API is running successfully!"}

# ---------------- WORKOUT ROUTES ---------------- #

# Get all workout plans
@app.get("/workouts")
def get_workouts():
    return workout_srv.get_all_workouts()

# Get a workout plan by ID
@app.get("/workouts/{workout_id}")
def get_workout(workout_id: int):
    return workout_srv.get_workout_by_id(workout_id)

# Create a new workout plan
@app.post("/workouts")
def create_workout(workout: dict):
    return workout_srv.create_workout(workout)

# Update an existing workout plan
@app.put("/workouts/{workout_id}")
def update_workout(workout_id: int, workout: dict):
    return workout_srv.update_workout(workout_id, workout)

# Delete a workout plan
@app.delete("/workouts/{workout_id}")
def delete_workout(workout_id: int):
    return workout_srv.delete_workout(workout_id)

# Optional: Get all workouts with trainer info (expanded)
@app.get("/workouts-with-trainers")
def get_workouts_with_trainers():
    return workout_srv.get_workouts_with_trainers()
