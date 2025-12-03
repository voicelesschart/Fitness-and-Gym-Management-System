const BASE_URL = "http://127.0.0.1:3000/workoutPlans";
const tableBody = document.querySelector("#workoutsTable tbody");
const addBtn = document.getElementById("addWorkoutBtn");

// Fetch all workouts
async function fetchWorkouts() {
  const response = await fetch(BASE_URL);
  const workouts = await response.json();
  renderWorkouts(workouts);
}

// Render workouts
function renderWorkouts(workouts) {
  tableBody.innerHTML = "";
  workouts.forEach(workout => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${workout.id}</td>
      <td>${workout.name}</td>
      <td>${workout.type}</td>
      <td>${workout.difficulty}</td>
      <td>${workout.duration} min</td>
      <td>${workout.trainer_id}</td>
      <td>${workout.description}</td>
      <td>
        <button class="action-btn" onclick="deleteWorkout('${workout.id}')">Delete</button>
      </td>
    `;
    tableBody.appendChild(row);
  });
}

// Add workout
addBtn.addEventListener("click", async () => {
  const workout = {
    name: document.getElementById("name").value,
    type: document.getElementById("type").value,
    difficulty: document.getElementById("difficulty").value,
    duration: document.getElementById("duration").value,
    trainer_id: document.getElementById("trainer_id").value,
    description: document.getElementById("description").value,
  };

  if (!workout.name || !workout.type) {
    alert("Please fill in at least workout name and type!");
    return;
  }

  await fetch(BASE_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(workout),
  });

  alert("Workout added successfully!");
  fetchWorkouts();
});

// Delete workout
async function deleteWorkout(id) {
  await fetch(`${BASE_URL}/${id}`, { method: "DELETE" });
  alert("Workout deleted!");
  fetchWorkouts();
}

// Initial load
fetchWorkouts();
