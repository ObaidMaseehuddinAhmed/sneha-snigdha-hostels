
import csv
import os
from datetime import datetime

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inquiries.csv")


def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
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


# Main website homepage
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# Server health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Sneha Snigdha Hostels API is running"
    })


# Save booking inquiry
@app.route("/submit_inquiry", methods=["POST"])
def submit_inquiry():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid request data"
        }), 400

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
        or not wing
        or not room
        or not join_date
        or not category
    ):
        return jsonify({
            "status": "error",
            "message": "Invalid or incomplete form data"
        }), 400

    try:
        init_csv()

        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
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
        }), 200

    except OSError:
        app.logger.exception("Could not save inquiry")
        return jsonify({
            "status": "error",
            "message": "Unable to save inquiry. Please try again."
        }), 500


if __name__ == "__main__":
    init_csv()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
