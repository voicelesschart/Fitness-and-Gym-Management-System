import GYM_backend_server.workout_service as server
from pprint import pprint

print("🏋️‍♂️ TESTING WORKOUT PLAN SERVICE (LIVE JSON SERVER) 🏋️‍♂️")

# 1️⃣ Fetch all workout plans
print("\n➡ Fetching all workout plans:")
all_workouts = server.get_all_workouts()
pprint(all_workouts)

# 2️⃣ Add a new workout plan
print("\n➡ Adding a new workout plan:")
new_plan = {
    "plan_name": "Cardio & Core Blast",
    "duration_weeks": 6,
    "trainer_id": 2,
    "description": "Includes HIIT, abs, and endurance sessions."
}
created_plan = server.create_workout(new_plan)
pprint(created_plan)

# 3️⃣ Fetch a workout plan by ID (1)
print("\n➡ Fetching workout plan by ID (1):")
workout = server.get_workout_by_id(1)
pprint(workout)

# 4️⃣ Update a workout plan
print("\n➡ Updating workout plan ID 1:")
updated_data = {
    "plan_name": "Power & Endurance Plan",
    "duration_weeks": 8,
    "trainer_id": 1,
    "description": "Focuses on strength building and stamina improvement."
}
updated_plan = server.update_workout(1, updated_data)
pprint(updated_plan)

# 5️⃣ Delete a workout plan
print("\n➡ Deleting workout plan ID 2:")
deleted_plan = server.delete_workout(2)
pprint(deleted_plan)

# 6️⃣ Fetch workouts with trainer info
print("\n➡ Fetching workouts with trainer info:")
workouts_with_trainers = server.get_workouts_with_trainers()
pprint(workouts_with_trainers)

print("\n✅ TESTING COMPLETED SUCCESSFULLY ✅")
