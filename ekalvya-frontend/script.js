// ==================================================
// GLOBALS
// ==================================================
let studentId = localStorage.getItem("student_id") || "";
const BASE_URL = "http://127.0.0.1:8000";

// ==================================================
// PAGE NAVIGATION
// ==================================================
function showPage(pageId) {
  document.querySelectorAll(".page").forEach(page => {
    page.style.display = "none";
  });
  document.getElementById(pageId).style.display = "block";
}

// ==================================================
// ON LOAD
// ==================================================
document.addEventListener("DOMContentLoaded", () => {
  showPage("loginPage");

  if (studentId) {
    document.getElementById("studentId").innerText =
      "Student ID: " + studentId;
  }
});

// ==================================================
// LOGIN (FAKE / DEMO)
// ==================================================
function login() {
  const email = document.getElementById("loginEmail").value;

  if (!email) {
    alert("Please enter email");
    return;
  }

  // Prefill onboarding email
  document.getElementById("email").value = email;

  showPage("onboardingPage");
}

// ==================================================
// HELPER
// ==================================================
function ensureStudent() {
  if (!studentId) {
    alert("Please create profile first");
    return false;
  }
  return true;
}

// ==================================================
// 1. CREATE PROFILE
// ==================================================
async function createProfile() {
  const name = document.getElementById("name").value;
  const email = document.getElementById("email").value;

  if (!name || !email) {
    alert("Enter name and email");
    return;
  }

  document.getElementById("studentId").innerText = "Creating profile...";

  try {
    const res = await fetch(`${BASE_URL}/onboarding/stage-1`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        full_name: name,
        email: email,
        phone: null,
        age: 21,
        gender: "Prefer not to say",
        city: "Chennai",
        state: "Tamil Nadu",
        tier: "Tier-2",
        native_language: "Tamil"
      })
    });

    const data = await res.json();

    if (!res.ok) {
      alert(data.detail || "Profile creation failed");
      return;
    }

    studentId = data.student_id;
    localStorage.setItem("student_id", studentId);

    document.getElementById("studentId").innerText =
      "Student ID: " + studentId;

    showPage("readinessPage");

  } catch (err) {
    alert("Backend not reachable");
  }
}

// ==================================================
// 2. CAREER READINESS
// ==================================================
async function checkReadiness() {
  if (!ensureStudent()) return;

  document.getElementById("readiness").innerText = "Checking readiness...";

  const res = await fetch(`${BASE_URL}/readiness/${studentId}`);
  const data = await res.json();

  document.getElementById("readiness").innerText =
    JSON.stringify(data, null, 2);
}

// ==================================================
// 3. ROADMAP
// ==================================================
async function getRoadmap() {
  if (!ensureStudent()) return;

  document.getElementById("roadmap").innerText = "Generating roadmap...";

  const res = await fetch(`${BASE_URL}/roadmap/${studentId}`);
  const data = await res.json();

  document.getElementById("roadmap").innerText =
    JSON.stringify(data, null, 2);
}

// ==================================================
// 4. RESOURCES
// ==================================================
async function getResources() {
  if (!ensureStudent()) return;

  document.getElementById("resources").innerText = "Fetching resources...";

  const res = await fetch(`${BASE_URL}/resources/${studentId}`);
  const data = await res.json();

  document.getElementById("resources").innerText =
    JSON.stringify(data, null, 2);
}

// ==================================================
// 5. PROGRESS & MOTIVATION
// ==================================================
async function updateProgress() {
  if (!ensureStudent()) return;

  document.getElementById("progress").innerText = "Updating progress...";

  const res = await fetch(
    `${BASE_URL}/progress/${studentId}?tasks_assigned=5&tasks_completed=3&quiz_attempted=true&streak_days=4`,
    { method: "POST" }
  );

  const data = await res.json();

  document.getElementById("progress").innerText =
    JSON.stringify(data, null, 2);

  // Progress bar animation
  const fill = document.getElementById("progressFill");
  if (fill && data.engagement_score !== undefined) {
    fill.style.width = data.engagement_score + "%";
  }
}

