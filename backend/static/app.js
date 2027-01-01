const box = document.getElementById("message");

function show(text, type) {
  box.textContent = text;
  box.className = "alert alert-" + type;
}

async function send(method, url, body) {
  try {
    const response = await fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: body && JSON.stringify(body),
    });
    const data = response.status === 204 ? null : await response.json();
    if (response.ok) return { data };
    const text = Array.isArray(data.detail)
      ? data.detail.map((e) => e.loc.at(-1) + ": " + e.msg).join(", ")
      : data.detail;
    show(text, "danger");
  } catch {
    show("Server error. Please try again.", "danger");
  }
  return null;
}

// show the success message after moving to the next page
function go(url, text) {
  sessionStorage.setItem("message", text);
  location.href = url;
}

const saved = sessionStorage.getItem("message");
if (saved) {
  show(saved, "success");
  sessionStorage.removeItem("message");
}

document.getElementById("issue-form")?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const id = event.target.dataset.id;
  const body = Object.fromEntries(new FormData(event.target));
  const result = await send(id ? "PATCH" : "POST", id ? "/issues/" + id : "/issues", body);
  if (result) go("/view/" + result.data.id, "Issue saved.");
});

document.querySelector("[data-status]")?.addEventListener("click", async (event) => {
  const { id, status } = event.target.dataset;
  if (await send("PATCH", "/issues/" + id, { status })) go("/view/" + id, "Status updated.");
});

document.querySelector("[data-delete]")?.addEventListener("click", async (event) => {
  if (!confirm("Delete this issue?")) return;
  if (await send("DELETE", "/issues/" + event.target.dataset.delete)) go("/", "Issue deleted.");
});
