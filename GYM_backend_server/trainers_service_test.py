import GYM_backend_server.trainers_service as server
from pprint import pprint

print("🏋️‍♂️ TESTING TRAINER SERVICE (LIVE JSON SERVER) 🏋️‍♂️")

# 1️⃣ Fetch all trainers
print("\n➡ Fetching all trainers:")
all_trainers = server.get_all_trainers()
pprint(all_trainers)

# 2️⃣ Add a new trainer
print("\n➡ Adding a new trainer:")
new_trainer = {
    "name": "Chris Evans",
    "specialization": "CrossFit & Functional Training",
    "experience_years": 4,
    "email": "chris.evans@gymfit.com",
    "phone": "9998877665"
}
created_trainer = server.create_trainer(new_trainer)
pprint(created_trainer)

# 3️⃣ Fetch a trainer by ID (1)
print("\n➡ Fetching trainer by ID (1):")
trainer = server.get_trainer_by_id(1)
pprint(trainer)

# 4️⃣ Update a trainer
print("\n➡ Updating trainer ID 1:")
updated_trainer = {
    "name": "Mike Johnson Updated",
    "specialization": "Advanced Weight Training & Conditioning",
    "experience_years": 8,
    "email": "mike.johnson.updated@gymfit.com",
    "phone": "9876543210"
}
updated = server.update_trainer(1, updated_trainer)
pprint(updated)

# 5️⃣ Delete a trainer
print("\n➡ Deleting trainer ID 2:")
deleted = server.delete_trainer(2)
pprint(deleted)

# 6️⃣ Fetch all trainers again to confirm updates
print("\n➡ Fetching all trainers after update/deletion:")
final_trainers = server.get_all_trainers()
pprint(final_trainers)

print("\n✅ TRAINER SERVICE TESTING COMPLETED SUCCESSFULLY ✅")
