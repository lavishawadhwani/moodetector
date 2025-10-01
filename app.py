from flask import Flask, render_template, request, jsonify
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

nltk.download('vader_lexicon')

app = Flask(__name__)

analyzer = SentimentIntensityAnalyzer()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_suggestion", methods=["POST"])
def get_suggestion():
    data = request.get_json()
    mood_text = data.get("mood", "")
    score = analyzer.polarity_scores(mood_text)["compound"]

    if score >= 0.5:
        suggestion = "You're in a great mood! Go for a walk, dance or call a friend! 🎉"
    elif score <= -0.5:
        suggestion = "Tough day? Try journaling, deep breathing, or your favorite comfort show. 💙"
    else:
        suggestion = "You're feeling neutral. Maybe read a poem, stretch a bit, or listen to calm music. ☁️"

    return jsonify({"suggestion": suggestion})

if __name__ == "__main__":
    app.run(debug=True)
