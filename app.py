
import csv
import os
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Temporary CORS setting for deployment testing
CORS(app, resources={r"/*": {"origins": "*"}})

CSV_FILE = "inquiries.csv"


def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Timestamp",
                "Full Name",
                "Phone",
                "Building Wing",
                "Room Preference",
                "Monthly Rent",
                "Joining Date",
                "Category"
            ])


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "Sneha Snigdha Hostels API is running"
    })


@app.route("/submit_inquiry", methods=["POST"])
def submit_inquiry():
    data = request.get_json(silent=True) or {}

    full_name = str(data.get("fullName", "")).strip()
    phone = str(data.get("phone", "")).strip()
    wing = str(data.get("wing", "")).strip()
    room = str(data.get("room", "")).strip()
    rent = str(data.get("rentAmount", "")).strip()
    join_date = str(data.get("joinDate", "")).strip()
    category = str(data.get("category", "")).strip()

    if (
        len(full_name) < 3
        or len(phone) != 10
        or not phone.isdigit()
        or not wing or not room or not join_date or not category
    ):
        return jsonify({
            "status": "error",
            "message": "Invalid or incomplete form data"
        }), 400

    init_csv()

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            full_name,
            phone,
            wing,
            room,
            rent,
            join_date,
            category
        ])

    return jsonify({
        "status": "success",
        "message": "Inquiry saved successfully"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
