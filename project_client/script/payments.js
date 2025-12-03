const BASE_URL = "http://127.0.0.1:3000/payments";
const tableBody = document.querySelector("#paymentsTable tbody");
const addBtn = document.getElementById("addPaymentBtn");

// Fetch all payments
async function fetchPayments() {
  const response = await fetch(BASE_URL);
  const payments = await response.json();
  renderPayments(payments);
}

// Render payments in table
function renderPayments(payments) {
  tableBody.innerHTML = "";
  payments.forEach(payment => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${payment.id}</td>
      <td>${payment.member_id}</td>
      <td>₹${payment.amount}</td>
      <td>${payment.date}</td>
      <td>${payment.method}</td>
      <td>${payment.status}</td>
      <td>
        <button class="action-btn" onclick="deletePayment('${payment.id}')">Delete</button>
      </td>
    `;
    tableBody.appendChild(row);
  });
}

// Add payment
addBtn.addEventListener("click", async () => {
  const payment = {
    member_id: document.getElementById("member_id").value,
    amount: document.getElementById("amount").value,
    date: document.getElementById("date").value,
    method: document.getElementById("method").value,
    status: document.getElementById("status").value,
  };

  if (!payment.member_id || !payment.amount) {
    alert("Please fill all required fields!");
    return;
  }

  await fetch(BASE_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payment)
  });

  alert("Payment added successfully!");
  fetchPayments();
});

// Delete payment
async function deletePayment(id) {
  await fetch(`${BASE_URL}/${id}`, { method: "DELETE" });
  alert("Payment deleted!");
  fetchPayments();
}

// Initial load
fetchPayments();
