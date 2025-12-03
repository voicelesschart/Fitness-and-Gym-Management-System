import requests
import json
from pprint import pprint
BASE_URL = "http://localhost:3000/trainers"  

def get_all_trainers():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to retrieve trainers", "status_code": response.status_code}


def get_trainer_by_id(trainer_id):
    response = requests.get(f"{BASE_URL}/{trainer_id}")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Trainer not found", "status_code": response.status_code}


def create_trainer(trainer_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.post(BASE_URL, data=json.dumps(trainer_data), headers=headers)
    if response.status_code == 201:
        return response.json()
    else:
        return {"error": "Failed to create trainer", "status_code": response.status_code}


def update_trainer(trainer_id, trainer_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f"{BASE_URL}/{trainer_id}", data=json.dumps(trainer_data), headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to update trainer", "status_code": response.status_code}


def delete_trainer(trainer_id):
    response = requests.delete(f"{BASE_URL}/{trainer_id}")
    if response.status_code == 200:
        return {"message": f"Trainer with ID {trainer_id} deleted successfully"}
    else:
        return {"error": "Failed to delete trainer", "status_code": response.status_code}

if __name__ == "__main__":
    print("🔹 Fetching all trainers from JSON Server...")
    trainers = get_all_trainers()
    pprint(trainers)

    print("\n🔹 Adding a new trainer...")
    new_trainer = {
        "name": "Lisa Turner",
        "specialization": "CrossFit & Nutrition",
        "experience_years": 6,
        "email": "lisa.turner@gymfit.com",
        "phone": "9991112233"
    }
    created = create_trainer(new_trainer)
    pprint(created)

    print("\n🔹 Fetching trainer by ID (1)...")
    trainer = get_trainer_by_id(1)
    pprint(trainer)

    print("\n🔹 Updating trainer ID 1...")
    updated_data = {
        "name": "Mike Johnson Updated",
        "specialization": "Strength Training & Conditioning",
        "experience_years": 7,
        "email": "mike.johnson.updated@gymfit.com",
        "phone": "9123456789"
    }
    updated = update_trainer(1, updated_data)
    pprint(updated)

    print("\n🔹 Deleting trainer ID 2...")
    deleted = delete_trainer(2)
    pprint(deleted)
