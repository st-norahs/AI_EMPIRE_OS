from flask import Flask, request, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "leads.json")

AFFILIATE_LINK = "https://your-affiliate-link-1.com"


# -------------------------
# SAVE LEADS FUNCTION
# -------------------------
def save_lead(email):

    data = []

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

    data.append({
        "email": email,
        "time": str(datetime.now())
    })

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

    print("[LEAD SAVED]", email)


# -------------------------
# ROUTES
# -------------------------
@app.route("/")
def home():
    return "AI Funnel Active"


@app.route("/capture", methods=["POST"])
def capture():

    email = request.form.get("email")

    if email:
        save_lead(email)

    # redirect to offer
    return redirect(AFFILIATE_LINK)


# -------------------------
# RUN SERVER
# -------------------------
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
