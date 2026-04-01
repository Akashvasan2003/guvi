const API = "http://127.0.0.1:5000";

function showMsg(type, text) {
  $("#msg").html(`<div class="alert alert-${type}">${text}</div>`);
}

$("#loginForm").on("submit", function (e) {
  e.preventDefault();

  const email    = $("#email").val().trim();
  const password = $("#password").val().trim();

  if (!email || !password) return showMsg("warning", "Please fill in all fields.");

  const $btn = $(this).find("button[type=submit]");
  $btn.addClass("loading").prop("disabled", true);

  $.ajax({
    url: `${API}/login`,
    method: "POST",
    contentType: "application/json",
    data: JSON.stringify({ email, password }),
    success: function (res) {
      localStorage.setItem("token", res.token);
      localStorage.setItem("email", email);
      showMsg("success", "Login successful! Redirecting…");
      setTimeout(() => (window.location.href = "profile.html"), 1000);
    },
    error: function (xhr) {
      showMsg("danger", xhr.responseJSON?.error || "Login failed.");
      $btn.removeClass("loading").prop("disabled", false);
    },
  });
});
