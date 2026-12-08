const search = document.querySelector("#note-search");
const notes = [...document.querySelectorAll("nav li")];
const status = document.querySelector("#search-status");

search.hidden = false;
search.labels[0].hidden = false;
search.addEventListener("input", () => {
  const query = search.value.trim().toLowerCase();
  for (const note of notes) {
    note.hidden = !note.textContent.toLowerCase().includes(query);
  }
  status.textContent = notes.every(note => note.hidden) ? "No matching notes." : "";
});
