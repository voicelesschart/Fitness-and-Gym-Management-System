import requests
import json
from pprint import pprint

BASE_URL = "http://localhost:3000/payments"

# 🔹 Get all payments
def get_all_payments():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to retrieve payments", "status_code": response.status_code}

# 🔹 Get payment by ID
def get_payment_by_id(payment_id):
    response = requests.get(f"{BASE_URL}/{payment_id}")
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Payment not found", "status_code": response.status_code}

# 🔹 Create new payment
def create_payment(payment_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.post(BASE_URL, data=json.dumps(payment_data), headers=headers)
    if response.status_code == 201:
        return response.json()
    else:
        return {"error": "Failed to create payment", "status_code": response.status_code}

# 🔹 Update payment by ID
def update_payment(payment_id, payment_data):
    headers = {'Content-Type': 'application/json'}
    response = requests.put(f"{BASE_URL}/{payment_id}", data=json.dumps(payment_data), headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to update payment", "status_code": response.status_code}

# 🔹 Delete payment by ID
def delete_payment(payment_id):
    response = requests.delete(f"{BASE_URL}/{payment_id}")
    if response.status_code == 200:
        return {"message": f"Payment with ID {payment_id} deleted successfully"}
    else:
        return {"error": "Failed to delete payment", "status_code": response.status_code}


if __name__ == "__main__":
    print("🔹 Fetching all payments...")
    payments = get_all_payments()
    pprint(payments)

    print("\n🔹 Adding a new payment...")
    new_payment = {
        "member_id": "1",
        "amount": 2000,
        "date": "2025-11-27",
        "status": "Pending",
        "method": "Cash"
    }
    created = create_payment(new_payment)
    pprint(created)

    print("\n🔹 Fetching payment by ID (1)...")
    payment = get_payment_by_id(1)
    pprint(payment)

    print("\n🔹 Updating payment ID 2...")
    updated_data = {
        "member_id": "2",
        "amount": 1250,
        "date": "2025-04-01",
        "status": "Paid",
        "method": "UPI"
    }
    updated = update_payment(2, updated_data)
    pprint(updated)

    print("\n🔹 Deleting payment ID 1...")
    deleted = delete_payment(1)
    pprint(deleted)
