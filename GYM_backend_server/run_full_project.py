import subprocess
import time
import webbrowser
import os

print("🚀 Launching Full Fitness & Gym Management System...\n")

# 1️⃣ Start JSON Server
print("🔹 Starting JSON Server...")
json_process = subprocess.Popen(["npx", "json-server", "--watch", "gym_domain.json"], shell=True)
time.sleep(3)

# 2️⃣ Start FastAPI servers
print("🔹 Starting FastAPI APIs...")

trainers_api = subprocess.Popen(["uvicorn", "trainers_api:app", "--port", "8001"])
members_api = subprocess.Popen(["uvicorn", "member_api:app", "--port", "8002"])
workouts_api = subprocess.Popen(["uvicorn", "workout_api:app", "--port", "8003"])
payments_api = subprocess.Popen(["uvicorn", "payments_api:app", "--port", "8004"])

time.sleep(5)

# 3️⃣ Start Frontend (serves index.html like Live Server)
print("🔹 Starting Frontend Server on http://127.0.0.1:5500 ...")
frontend_path = os.path.join(os.path.dirname(os.getcwd()), "project_client")
os.chdir(frontend_path)

frontend_process = subprocess.Popen(["python", "-m", "http.server", "5500"])

# 4️⃣ Auto-open browser
time.sleep(3)
webbrowser.open("http://127.0.0.1:5500/index.html")

print("\n✅ All servers are up and running!")
print("📡 Backend APIs:")
print("   - JSON Server:     http://127.0.0.1:3000")
print("   - Trainers API:    http://127.0.0.1:8001/docs")
print("   - Members API:     http://127.0.0.1:8002/docs")
print("   - Workouts API:    http://127.0.0.1:8003/docs")
print("   - Payments API:    http://127.0.0.1:8004/docs")
print("\n🌐 Frontend:")
print("   - http://127.0.0.1:5500/index.html")

print("\nPress CTRL + C to stop everything.")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🛑 Shutting down all servers...")
    json_process.terminate()
    trainers_api.terminate()
    members_api.terminate()
    workouts_api.terminate()
    payments_api.terminate()
    frontend_process.terminate()
    print("✅ All processes stopped successfully.")
