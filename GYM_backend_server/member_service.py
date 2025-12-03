import requests
import json
from pprint import pprint

# 🔗 Base URL for your JSON Server
BASE_URL = "http://localhost:3000/members"  # change port if needed (e.g. 4000)

# ✅ Get all members
def get_all_members():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to retrieve members", "status_code": response.status_code}

# ✅ Get a member by ID
def get_member_by_id(member_id):
    response = requests.get(f"{BASE_URL}/{member_id}")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Member not found", "status_code": response.status_code}

# ✅ Create a new member
def create_member(member_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.post(BASE_URL, data=json.dumps(member_data), headers=headers)
    if response.status_code == 201:
        return response.json()
    else:
        return {"error": "Failed to create member", "status_code": response.status_code}

# ✅ Update an existing member
def update_member(member_id, member_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f"{BASE_URL}/{member_id}", data=json.dumps(member_data), headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to update member", "status_code": response.status_code}

# ✅ Delete a member
def delete_member(member_id):
    response = requests.delete(f"{BASE_URL}/{member_id}")
    if response.status_code == 200:
        return {"message": f"Member with ID {member_id} deleted successfully"}
    else:
        return {"error": "Failed to delete member", "status_code": response.status_code}

# ✅ Test the functions
if __name__ == "__main__":
    print("🔹 Fetching all members from JSON Server...")
    all_members = get_all_members()
    pprint(all_members)

    print("\n🔹 Adding a new member...")
    new_member = {
        "name": "Alex Brown",
        "age": 30,
        "gender": "Male",
        "email": "alex.brown@example.com",
        "phone": "9876501234",
        "membership_type": "Platinum",
        "join_date": "2025-11-27",
        "trainer_id": 1
    }
    created = create_member(new_member)
    pprint(created)

    print("\n🔹 Fetching member by ID (1)...")
    member = get_member_by_id(1)
    pprint(member)

    print("\n🔹 Updating member ID 1...")
    updated_data = {
        "name": "John Doe Updated",
        "age": 26,
        "gender": "Male",
        "email": "john_updated@example.com",
        "phone": "9876543210",
        "membership_type": "Gold Plus",
        "join_date": "2025-01-10",
        "trainer_id": 1
    }
    updated = update_member(1, updated_data)
    pprint(updated)

    print("\n🔹 Deleting member ID 2...")
    deleted = delete_member(2)
    pprint(deleted)
