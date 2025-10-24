# ----------------------------------------------------------
# COOLIFY - Simple IoT AC Controller
# Backend: Python Flask
# Database: MongoDB (Atlas)
# ----------------------------------------------------------

from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from datetime import datetime
import os

# ----------------------------------------------------------
# 1️⃣ Flask app initialization
# ----------------------------------------------------------
app = Flask(__name__)

# ----------------------------------------------------------
# 2️⃣ MongoDB connection (from environment variable on Render)
# ----------------------------------------------------------
MONGO_URI = os.getenv("MONGO_URI", "your_mongodb_connection_url_here")
client = MongoClient(MONGO_URI)
db = client["coolify_db"]
logs = db["ac_logs"]

# ----------------------------------------------------------
# 3️⃣ Store AC state (ON/OFF)
# ----------------------------------------------------------
ac_state = "OFF"

# ----------------------------------------------------------
# 4️⃣ Home route - Show HTML page
# ----------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")

# ----------------------------------------------------------
# 5️⃣ API to handle ON/OFF button clicks
# ----------------------------------------------------------
@app.route("/toggle", methods=["POST"])
def toggle_ac():
    global ac_state
    action = request.form.get("action")

    if action == "ON":
        ac_state = "ON"
    elif action == "OFF":
        ac_state = "OFF"

    # Log action into MongoDB
    logs.insert_one({
        "action": ac_state,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return jsonify({"status": "success", "state": ac_state})

# ----------------------------------------------------------
# 6️⃣ API to get current AC state
# ----------------------------------------------------------
@app.route("/state")
def get_state():
    return jsonify({"ac_state": ac_state})

# ----------------------------------------------------------
# 7️⃣ Run app locally (Render uses gunicorn)
# ----------------------------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
