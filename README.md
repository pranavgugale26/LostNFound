# 🎒 LostNFound

LostNFound is a college-based Lost & Found Management System built using **Flask (Python)**, **HTML**, **CSS**, and **JavaScript**.

It allows students to report lost or found items, upload images, and track item status through a clean, modern, and interactive dashboard.

---

## 🚀 Features

- 🔐 User Authentication (Login / Signup)
- 🖼 Upload images of lost/found items
- 📅 Custom date & time selection
- 📍 Add item location & detailed description
- 📊 Clean dashboard with categories
- 🔔 Notification for items reported in last 6 hours
- 🗑 Mark item as found (auto deletion)
- 🎨 Modern UI with responsive layout
- 🧑‍🎓 Designed specifically for college campuses

---

## 🛠 Tech Stack

- **Backend:** Python (Flask)
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Authentication:** Flask Sessions
- **Charts / UI Enhancements:** Chart.js

---

## 📂 Project Structure

LostNFound/
│
├── app.py
├── database.db
├── requirements.txt
│
├── static/
│ ├── css/style.css
│ ├── js/main.js
│ └── images/
│
├── templates/
│ ├── base.html
│ ├── login.html
│ ├── signup.html
│ ├── dashboard.html
│ └── add_item.html
│
└── uploads/


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/LostNFound.git
cd LostNFound

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt

### 4️⃣ Run the Application

```bash
python app.py

Open in browser:

```bash
http://127.0.0.1:5000/
