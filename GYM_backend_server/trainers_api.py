from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import trainers_service as trainer_srv

app = FastAPI(title="Trainer Management API")

# Allow all CORS (so frontend or other APIs can connect)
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
    return {"message": "Trainer API is running successfully!"}

# ---------------- TRAINER ROUTES ---------------- #

# Get all trainers
@app.get("/trainers")
def get_trainers():
    return trainer_srv.get_all_trainers()

# Get a trainer by ID
@app.get("/trainers/{trainer_id}")
def get_trainer(trainer_id: int):
    return trainer_srv.get_trainer_by_id(trainer_id)

# Create a new trainer
@app.post("/trainers")
def create_trainer(trainer: dict):
    return trainer_srv.create_trainer(trainer)

# Update an existing trainer
@app.put("/trainers/{trainer_id}")
def update_trainer(trainer_id: int, trainer: dict):
    return trainer_srv.update_trainer(trainer_id, trainer)

# Delete a trainer
@app.delete("/trainers/{trainer_id}")
def delete_trainer(trainer_id: int):
    return trainer_srv.delete_trainer(trainer_id)
