from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import member_service as member_srv  # singular

app = FastAPI(title="Member Management API")

# Allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Member API is running successfully!"}

@app.get("/members")
def get_members():
    return member_srv.get_all_members()

@app.get("/members/{member_id}")
def get_member(member_id: int):
    return member_srv.get_member_by_id(member_id)

@app.post("/members")
def create_member(member: dict):
    return member_srv.create_member(member)

@app.put("/members/{member_id}")
def update_member(member_id: int, member: dict):
    return member_srv.update_member(member_id, member)

@app.delete("/members/{member_id}")
def delete_member(member_id: int):
    return member_srv.delete_member(member_id)
