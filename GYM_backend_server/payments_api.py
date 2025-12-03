from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import payments_service as payment_srv  # ✅ matches your file name

app = FastAPI(title="Payments Management API")

# Enable CORS (so frontend or other APIs can access it)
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
    return {"message": "Payments API is running successfully!"}

# ---------------- PAYMENT ROUTES ---------------- #

# Get all payments
@app.get("/payments")
def get_payments():
    return payment_srv.get_all_payments()

# Get a payment by ID
@app.get("/payments/{payment_id}")
def get_payment(payment_id: int):
    return payment_srv.get_payment_by_id(payment_id)

# Create a new payment
@app.post("/payments")
def create_payment(payment: dict):
    return payment_srv.create_payment(payment)

# Update an existing payment
@app.put("/payments/{payment_id}")
def update_payment(payment_id: int, payment: dict):
    return payment_srv.update_payment(payment_id, payment)

# Delete a payment
@app.delete("/payments/{payment_id}")
def delete_payment(payment_id: int):
    return payment_srv.delete_payment(payment_id)
