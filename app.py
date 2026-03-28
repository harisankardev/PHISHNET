from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_phishing_logic(url):
    url = url.lower()
    score = 0
    reasons = []

    if len(url) > 75:
        score += 1
        reasons.append("URL length is suspicious")

    if "@" in url:
        score += 1
        reasons.append("URL contains '@' symbol")

    if re.search(r"\b\d{1,3}(\.\d{1,3}){3}\b", url):
        score += 1
        reasons.append("IP address detected in URL")

    if url.count("//") > 1:
        score += 1
        reasons.append("Multiple redirects (//) found")

    if url.count(".") > 4:
        score += 1
        reasons.append("Too many dots in URL")

    keywords = ["free", "verify", "login", "update", "secure", "account"]
    for word in keywords:
        if word in url:
            score += 1
            reasons.append(f"Suspicious keyword found: {word}")

    if score <= 2:
        level = "LOW RISK – Safe Website ✅"
        color = "green"
    elif score <= 5:
        level = "MEDIUM RISK – Be Cautious ⚠️"
        color = "orange"
    else:
        level = "HIGH RISK – Phishing Website 🚨"
        color = "red"

    return {
        "score": score,
        "level": level,
        "color": color,
        "reasons": reasons
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        url = request.form["url"]
        result = check_phishing_logic(url)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
