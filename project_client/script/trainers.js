const BASE_URL = "http://127.0.0.1:3000/trainers";
const tableBody = document.querySelector("#trainersTable tbody");
const addBtn = document.getElementById("addTrainerBtn");

// Fetch all trainers
async function fetchTrainers() {
  const response = await fetch(BASE_URL);
  const trainers = await response.json();
  renderTrainers(trainers);
}

// Render trainers in table
function renderTrainers(trainers) {
  tableBody.innerHTML = "";
  trainers.forEach(trainer => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${trainer.id}</td>
      <td>${trainer.name}</td>
      <td>${trainer.specialization}</td>
      <td>${trainer.experience_years}</td>
      <td>${trainer.email}</td>
      <td>${trainer.phone}</td>
      <td>
        <button class="action-btn" onclick="deleteTrainer('${trainer.id}')">Delete</button>
      </td>
    `;
    tableBody.appendChild(row);
  });
}

// Add new trainer
addBtn.addEventListener("click", async () => {
  const trainer = {
    name: document.getElementById("name").value,
    specialization: document.getElementById("specialization").value,
    experience_years: document.getElementById("experience_years").value,
    email: document.getElementById("email").value,
    phone: document.getElementById("phone").value,
  };

  if (!trainer.name || !trainer.email) {
    alert("Please fill in all required fields!");
    return;
  }

  await fetch(BASE_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(trainer),
  });

  alert("Trainer added successfully!");
  fetchTrainers();
});

// Delete trainer
async function deleteTrainer(id) {
  await fetch(`${BASE_URL}/${id}`, { method: "DELETE" });
  alert("Trainer deleted!");
  fetchTrainers();
}

// Load trainers initially
fetchTrainers();
