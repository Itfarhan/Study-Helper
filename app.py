from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# OpenRouter API Key
API_KEY = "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"

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""

    if request.method == "POST":
        user_input = request.form.get("question")
        mode = request.form.get("mode")

        if mode == "explain":
            prompt = f"Explain this topic in very simple student-friendly language:\n{user_input}"
        elif mode == "summary":
            prompt = f"Make a short and clear summary of the following topic:\n{user_input}"
        elif mode == "mcqs":
            prompt = f"Generate 5 MCQs with correct answers from this topic:\n{user_input}"
        else:
            prompt = user_input

        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=data
        )

        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
        else:
            answer = "Error: Unable to get response from AI."

    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
