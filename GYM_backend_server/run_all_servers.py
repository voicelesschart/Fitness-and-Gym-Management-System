import subprocess
import time
import webbrowser

# ---------- CONFIGURATION ----------
json_server_file = "gym_domain.json"

servers = [
    {"name": "JSON Server", "command": f"json-server --watch {json_server_file} --port 3000"},
    {"name": "Trainers API", "command": "uvicorn trainers_api:app --reload --port 8001"},
    {"name": "Member API", "command": "uvicorn member_api:app --reload --port 8002"},
    {"name": "Workouts API", "command": "uvicorn workout_api:app --reload --port 8003"},
    {"name": "Payments API", "command": "uvicorn payments_api:app --reload --port 8004"},
]

# ---------- RUNNING ----------
processes = []

print("\n🚀 Starting all servers for the Fitness & Gym Management System...\n")

# Start JSON Server first
print("🔹 Starting JSON Server...")
json_proc = subprocess.Popen(servers[0]["command"], shell=True)
processes.append(json_proc)
time.sleep(3)  # Give it a few seconds to start

# Start FastAPI servers
for srv in servers[1:]:
    print(f"🔹 Starting {srv['name']}...")
    proc = subprocess.Popen(srv["command"], shell=True)
    processes.append(proc)
    time.sleep(2)

print("\n✅ All servers are running!\n")
print("📡 Available Services:")
print("   - JSON Server:     http://127.0.0.1:3000")
print("   - Trainers API:    http://127.0.0.1:8001/docs")
print("   - Member API:     http://127.0.0.1:8002/docs")
print("   - Workouts API:    http://127.0.0.1:8003/docs")
print("   - Payments API:    http://127.0.0.1:8004/docs")

# Open all docs in browser automatically
time.sleep(5)
webbrowser.open("http://127.0.0.1:3000")
webbrowser.open("http://127.0.0.1:8001/docs")
webbrowser.open("http://127.0.0.1:8002/docs")
webbrowser.open("http://127.0.0.1:8003/docs")
webbrowser.open("http://127.0.0.1:8004/docs")

print("\nPress CTRL + C to stop all servers.\n")

# Keep script running until user stops it
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🛑 Stopping all servers...")
    for proc in processes:
        proc.terminate()
    print("✅ All servers stopped successfully.")
