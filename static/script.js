async function getSuggestion() {
    const moodInput = document.getElementById("moodInput").value;

    const response = await fetch("/get_suggestion", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ mood: moodInput })
    });

    const data = await response.json();
    document.getElementById("suggestionBox").innerText = data.suggestion;
}

