const API   = "http://127.0.0.1:5000";
const token = localStorage.getItem("token");
const email = localStorage.getItem("email");

function showMsg(type, text) {
  $("#msg").html(`<div class="alert alert-${type}">${text}</div>`);
}

// Guard
if (!token) window.location.href = "login.html";

// Show email + avatar initial
$("#userEmail").text(email || "");
$("#avatarInitial").text(email ? email[0].toUpperCase() : "?");

// Fetch profile
$.ajax({
  url: `${API}/profile`,
  method: "GET",
  headers: { Authorization: token },
  success: function (res) {
    if (res.profile) {
      const p = res.profile;
      $("#age").val(p.age || "");
      $("#dob").val(p.dob || "");
      $("#contact").val(p.contact || "");
    }
  },
  error: function (xhr) {
    if (xhr.status !== 404) showMsg("danger", "Could not load profile.");
  },
});

// Save profile
$("#profileForm").on("submit", function (e) {
  e.preventDefault();

  const age     = $("#age").val().trim();
  const dob     = $("#dob").val();
  const contact = $("#contact").val().trim();

  if (!age || !dob || !contact)    return showMsg("warning", "Please fill in all fields.");
  if (!/^\d{10}$/.test(contact))   return showMsg("warning", "Contact must be a 10-digit number.");

  const $btn = $(this).find("button[type=submit]");
  $btn.addClass("loading").prop("disabled", true);

  $.ajax({
    url: `${API}/profile`,
    method: "POST",
    contentType: "application/json",
    headers: { Authorization: token },
    data: JSON.stringify({ age: parseInt(age), dob, contact }),
    success: function (res) {
      showMsg("success", "✓ Profile saved successfully!");
      $btn.removeClass("loading").prop("disabled", false);
    },
    error: function (xhr) {
      showMsg("danger", xhr.responseJSON?.error || "Failed to save profile.");
      $btn.removeClass("loading").prop("disabled", false);
    },
  });
});

// Logout
$("#logoutBtn").on("click", function () {
  localStorage.removeItem("token");
  localStorage.removeItem("email");
  window.location.href = "login.html";
});
