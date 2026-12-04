# 🏢 Sneha Snigdha Hostels — Full-Stack Booking & Resident Portal

A responsive, multi-theme hostel management and booking web application built for **Sneha Snigdha Hostels (Moosarambagh, Hyderabad)**, featuring separate dedicated wings for Boys and Girls, dynamic pricing, weekly mess schedules, strict client/server validation, and a post-booking month-end rent payment portal.

## ✨ Key Features
- **Dynamic Wing & Theme Switcher:** Instant toggle between **Boys Separate Building** (Royal Navy theme) and **Girls Separate Building** (Plum Berry theme) with wing-specific photo galleries.
- **Transparent Tariff & Rules:** Clear room-sharing pricing cards (2, 3, 4, and 5 sharing), zero refundable security deposit policy, and hostel conduct/laundry guidelines.
- **Weekly Food Menu & Timings:** Structured meal schedule covering Morning Tiffin, Lunch, and Dinner with non-veg day indicators.
- **Strict Validation & WhatsApp Integration:** 10-digit mobile number enforcement, full form validation, and pre-filled WhatsApp booking inquiries.
- **Post-Booking Resident Payment Portal:** Automatically unlocks after booking confirmation, offering dynamic UPI QR code generation, direct UPI app deep-linking, and cash receipt confirmation.
- **Flask CSV Backend:** Logs validated inquiries directly into `inquiries.csv` via a REST endpoint (`/submit_inquiry`).

## 🛠️ Tech Stack
- **Frontend:** HTML5, CSS3 (Custom Properties / Responsive Grid), Vanilla JavaScript
- **Backend:** Python 3, Flask

## 🚀 Local Setup & Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/sneha-snigdha-hostels.git
   cd sneha-snigdha-hostels
2. Install dependencies:
    ```bash
    pip install -r requirements.txt
3. Run the application:
    ```bash
    python app.py
4. Open http://127.0.0.1:5000 in your browser.
