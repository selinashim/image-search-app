const form = document.getElementById("search-form");
const input = document.getElementById("query");
const statusEl = document.getElementById("status");
const resultsEl = document.getElementById("results");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const q = input.value.trim();
  if (!q) return;
  const mode = document.getElementById("ai-mode").checked ? "ai" : "basic";
  statusEl.textContent = mode === "ai" ? "Ranking with AI..." : "Searching...";
  resultsEl.innerHTML = "";
  try {
    const res = await fetch(`http://127.0.0.1:8000/search?q=${encodeURIComponent(q)}&mode=${mode}`);
    if (!res.ok) throw new Error("Server error: " + res.status);
    const items = await res.json();
    statusEl.textContent = items.length
      ? `Found ${items.length} ${items.length === 1 ? "image" : "images"}.`
      : "No results found.";
    for (const it of items) {
      const fig = document.createElement("figure");
      const img = document.createElement("img");
      img.src = it.thumbnail || it.url;
      img.alt = it.title || q;
      const cap = document.createElement("figcaption");
      const link = document.createElement("a");
      link.href = it.source_page;
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = `${it.title || "Untitled"} · ${it.creator || "Unknown creator"} · ${(it.license || "").toUpperCase()}`;
      cap.appendChild(link);
      fig.append(img, cap);
      resultsEl.appendChild(fig);
    }
  } catch (err) {
    statusEl.textContent = "Something went wrong: " + err.message;
  }
});