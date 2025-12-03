import payments_service as server
from pprint import pprint

print("💳 TESTING PAYMENTS SERVICE (LIVE JSON SERVER) 💳")

# 1️⃣ Fetch all payments
print("\n➡ Fetching all payments:")
all_payments = server.get_all_payments()
pprint(all_payments)

# 2️⃣ Add a new payment
print("\n➡ Adding a new payment:")
new_payment = {
    "member_id": "1",
    "amount": 2000,
    "date": "2025-11-27",
    "status": "Pending",
    "method": "Cash"
}
created_payment = server.create_payment(new_payment)
pprint(created_payment)

# 3️⃣ Fetch a payment by ID (1)
print("\n➡ Fetching payment by ID (1):")
payment = server.get_payment_by_id(1)
pprint(payment)

# 4️⃣ Update a payment
print("\n➡ Updating payment ID 2:")
updated_payment = {
    "member_id": "2",
    "amount": 1250,
    "date": "2025-04-01",
    "status": "Paid",
    "method": "UPI"
}
updated = server.update_payment(2, updated_payment)
pprint(updated)

# 5️⃣ Delete a payment
print("\n➡ Deleting payment ID 1:")
deleted = server.delete_payment(1)
pprint(deleted)

# 6️⃣ Fetch all payments again to confirm updates
print("\n➡ Fetching all payments after update/deletion:")
final_payments = server.get_all_payments()
pprint(final_payments)

print("\n✅ PAYMENTS SERVICE TESTING COMPLETED SUCCESSFULLY ✅")
