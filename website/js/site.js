(function () {
  var el = document.getElementById("api-note");
  if (!el) return;

  var params = new URLSearchParams(window.location.search);
  var apiBase =
    window.CIPHERMIND_API ||
    params.get("api") ||
    (window.location.hostname === "127.0.0.1" || window.location.hostname === "localhost"
      ? "http://127.0.0.1:8888"
      : "");

  if (!apiBase) {
    el.textContent =
      "Worker not checked from here (static host). Run ciphermind_server.py on your machine, then open localhost.";
    return;
  }

  fetch(apiBase.replace(/\/$/, "") + "/health", { mode: "cors" })
    .then(function (r) {
      return r.json();
    })
    .then(function (d) {
      el.classList.add("live");
      el.textContent =
        "Worker up at " +
        apiBase +
        " · v" +
        (d.version || "?") +
        " · " +
        (d.total_tools_available || 0) +
        " tools on PATH";
    })
    .catch(function () {
      el.classList.add("down");
      el.textContent =
        "No worker at " +
        apiBase +
        " yet — start ciphermind_server.py, or pass ?api=http://host:8888";
    });
})();
