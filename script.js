function checkPhishing() {
    const url = document.getElementById("urlInput").value;
    const resultDiv = document.getElementById("result");

    if (url.trim() === "") {
        resultDiv.innerHTML = "Please enter a valid URL.";
        resultDiv.className = "medium-risk";
        return;
    }

    fetch("/check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ url: url })
    })
    .then(response => response.json())
    .then(data => {
        resultDiv.className = data.css;
        resultDiv.innerHTML = `
            Risk Score: ${data.score}<br>
            ${data.level}
        `;
    });
}
