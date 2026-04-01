const API = "http://127.0.0.1:5000";

function showMsg(type, text) {
  $("#msg").html(`<div class="alert alert-${type}">${text}</div>`);
}

$("#registerForm").on("submit", function (e) {
  e.preventDefault();

  const email    = $("#email").val().trim();
  const password = $("#password").val().trim();

  if (!email || !password)      return showMsg("warning", "Please fill in all fields.");
  if (password.length < 6)      return showMsg("warning", "Password must be at least 6 characters.");

  const $btn = $(this).find("button[type=submit]");
  $btn.addClass("loading").prop("disabled", true);

  $.ajax({
    url: `${API}/register`,
    method: "POST",
    contentType: "application/json",
    data: JSON.stringify({ email, password }),
    success: function (res) {
      showMsg("success", "Account created! Redirecting to login…");
      setTimeout(() => (window.location.href = "login.html"), 1500);
    },
    error: function (xhr) {
      showMsg("danger", xhr.responseJSON?.error || "Registration failed.");
      $btn.removeClass("loading").prop("disabled", false);
    },
  });
});
