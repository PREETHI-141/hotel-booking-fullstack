const API = "http://127.0.0.1:5000";

/* ================= AUTH ================= */

// Signup
function signup() {
  fetch(`${API}/signup`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      username: username.value,
      email: email.value,
      password: password.value
    })
  })
  .then(() => {
    alert("Signup successful");
    window.location = "login.html";
  });
}

// Login
function login() {
  fetch(`${API}/login`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      email: email.value,
      password: password.value
    })
  })
  .then(res => res.json())
  .then(data => {
    if (data.success) {
      localStorage.setItem("loggedIn", "true");
      window.location = "home.html";
    } else {
      alert("Invalid email or password");
    }
  });
}

// Logout
function logout() {
  localStorage.removeItem("loggedIn");
  window.location = "login.html";
}

// Protect user pages
function protectUserPage() {
  if (!localStorage.getItem("loggedIn")) {
    window.location = "login.html";
  }
}

/* ================= ROOMS ================= */

function loadRooms() {
  fetch(`${API}/rooms`)
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("rooms");
      if (!container) return;

      container.innerHTML = "";
      data.forEach(room => {
        container.innerHTML += `
          <div class="card">
            <img src="${room.image}" width="100%">
            <h3>${room.name}</h3>
            <p>₹${room.price}</p>
            <p style="color:${room.available ? 'green':'red'}">
              ${room.available ? 'Available' : 'Not Available'}
            </p>
            <button onclick="bookRoom('${room.name}')">Book Now</button>
          </div>
        `;
      });
    });
}

function bookRoom(room) {
  localStorage.setItem("room", room);
  window.location = "booking.html";
}

/* ================= BOOKING ================= */

function confirmBooking() {
  fetch(`${API}/book`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({
      username: user.value,
      room: localStorage.getItem("room"),
      phone: phone.value,
      checkin: date.value
    })
  })
  .then(() => {
    alert("Booking confirmed");
    window.location = "payment.html";
  });
}
