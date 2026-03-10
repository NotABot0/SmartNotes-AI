const form = document.getElementById("noteForm");
const input = document.getElementById("noteInput");
const box = document.getElementById("suggestionBox");

form.addEventListener("submit", async function(e) {

    e.preventDefault();

    const note = input.value;

    const response = await fetch("http://127.0.0.1:5000/suggest", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ note: note })
    });

    const data = await response.json();

    box.style.display = "block";
    box.innerHTML =
        "Sentiment: " + data.sentiment +
        "<br>Category: " + data.category +
        "<br>Suggestion: " + data.suggestion;
});