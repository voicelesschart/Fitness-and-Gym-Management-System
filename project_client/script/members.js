const BASE_URL = "http://127.0.0.1:3000/members";
const tableBody = document.querySelector("#membersTable tbody");
const addBtn = document.getElementById("addMemberBtn");

// Helper to show a friendly error inside the table when fetch fails
function showFetchError(msg) {
  if (!tableBody) return console.warn('members table not found -', msg);
  tableBody.innerHTML = `<tr><td colspan="9" style="text-align:center;color:#a00">${msg}</td></tr>`;
}

// Fetch all members
async function fetchMembers() {
  try {
    const response = await fetch(BASE_URL);
    if (!response.ok) throw new Error(`API returned ${response.status}`);
    const members = await response.json();
    renderMembers(members);
  } catch (err) {
    console.error('fetchMembers error:', err);
    showFetchError('Unable to load members. Make sure Live Server is running and the backend API is available at http://127.0.0.1:3000');
  }
}

// Render all members
function renderMembers(members) {
  if (!tableBody) return console.warn('members table missing — page layout may be different');
  tableBody.innerHTML = "";
  members.forEach(member => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${member.id}</td>
      <td>${member.name}</td>
      <td>${member.age}</td>
      <td>${member.gender}</td>
      <td>${member.email}</td>
      <td>${member.phone}</td>
      <td>${member.membership_type}</td>
      <td>${member.trainer_id}</td>
      <td>
        <button class="action-btn" onclick="deleteMember('${member.id}')">Delete</button>
      </td>
    `;
    tableBody.appendChild(row);
  });
}

// Add new member
if (addBtn) {
  addBtn.addEventListener("click", async () => {
  const member = {
    name: document.getElementById("name").value,
    age: document.getElementById("age").value,
    gender: document.getElementById("gender").value,
    email: document.getElementById("email").value,
    phone: document.getElementById("phone").value,
    membership_type: document.getElementById("membership_type").value,
    join_date: document.getElementById("join_date").value,
    trainer_id: document.getElementById("trainer_id").value,
  };

  if (!member.name || !member.email) {
    alert("Please fill in at least name and email!");
    return;
  }

    try {
      await fetch(BASE_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(member)
  });

      alert("Member added successfully!");
      fetchMembers();
    } catch (err) {
      console.error('add member failed:', err);
      alert('Failed to add member. Confirm the backend is running and CORS allows requests from this origin.');
    }
  });
} else {
  // If there's no add button on the page the script was loaded on, don't fail.
  console.info('Add member button not present on this page.');
}

// Delete a member
async function deleteMember(id) {
  try {
    const resp = await fetch(`${BASE_URL}/${id}`, { method: "DELETE" });
    if (!resp.ok) throw new Error(`delete returned ${resp.status}`);
    alert("Member deleted!");
    fetchMembers();
  } catch (err) {
    console.error('deleteMember failed:', err);
    alert('Unable to delete member — check backend availability and CORS.');
  }
}

// Initial load
fetchMembers();
