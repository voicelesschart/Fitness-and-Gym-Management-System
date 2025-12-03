import requests
import json
from pprint import pprint

# 🔗 Base URL for your JSON Server (Workout Plans)
BASE_URL = "http://localhost:3000/workoutPlans"  # change port if needed

# ✅ Get all workout plans
def get_all_workouts():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to retrieve workout plans", "status_code": response.status_code}

# ✅ Get a workout plan by ID
def get_workout_by_id(workout_id):
    response = requests.get(f"{BASE_URL}/{workout_id}")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Workout not found", "status_code": response.status_code}

# ✅ Create a new workout plan
def create_workout(workout_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.post(BASE_URL, data=json.dumps(workout_data), headers=headers)
    if response.status_code == 201:
        return response.json()
    else:
        return {"error": "Failed to create workout", "status_code": response.status_code}

# ✅ Update an existing workout plan
def update_workout(workout_id, workout_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f"{BASE_URL}/{workout_id}", data=json.dumps(workout_data), headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to update workout", "status_code": response.status_code}

# ✅ Delete a workout plan
def delete_workout(workout_id):
    response = requests.delete(f"{BASE_URL}/{workout_id}")
    if response.status_code == 200:
        return {"message": f"Workout plan with ID {workout_id} deleted successfully"}
    else:
        return {"error": "Failed to delete workout", "status_code": response.status_code}

# 🔍 (Optional) Get all workout plans with trainer info
def get_workouts_with_trainers():
    response = requests.get("http://localhost:3000/workoutPlans?_expand=trainer")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to fetch workouts with trainers", "status_code": response.status_code}


# ✅ Test the functions
if __name__ == "__main__":
    print("🔹 Fetching all workout plans...")
    workouts = get_all_workouts()
    pprint(workouts)

    print("\n🔹 Adding a new workout plan...")
    new_workout = {
        "plan_name": "Full Body Strength Plan",
        "duration_weeks": 10,
        "trainer_id": 1,
        "description": "A balanced plan targeting all muscle groups with progressive overload."
    }
    created = create_workout(new_workout)
    pprint(created)

    print("\n🔹 Fetching workout by ID (1)...")
    workout = get_workout_by_id(1)
    pprint(workout)

    print("\n🔹 Updating workout ID 1...")
    updated_data = {
        "plan_name": "Advanced Muscle Gain Plan",
        "duration_weeks": 12,
        "trainer_id": 1,
        "description": "Focuses on hypertrophy, compound lifts, and proper recovery."
    }
    updated = update_workout(1, updated_data)
    pprint(updated)

    print("\n🔹 Deleting workout ID 2...")
    deleted = delete_workout(2)
    pprint(deleted)

    print("\n🔹 Fetching workouts with trainer info...")
    workouts_with_trainers = get_workouts_with_trainers()
    pprint(workouts_with_trainers)
