"""
The Most Dangerous Writing App - Flask edition (Day 90, 100 Days of Code)

Run:
    pip install flask
    python app.py
Then open http://127.0.0.1:5000 in your browser.

Optional: change the time limit with a query string, e.g. http://127.0.0.1:5000/?seconds=10
"""
from flask import Flask, render_template, request

app = Flask(__name__)

DEFAULT_SECONDS = 5
MIN_SECONDS = 2
MAX_SECONDS = 60


@app.route("/")
def home():
    # Let the user pick a timeout via ?seconds=, but keep it within a sane range.
    seconds = request.args.get("seconds", default=DEFAULT_SECONDS, type=int)
    seconds = max(MIN_SECONDS, min(MAX_SECONDS, seconds))
    return render_template("index.html", seconds=seconds)


if __name__ == "__main__":
    app.run(debug=True)
