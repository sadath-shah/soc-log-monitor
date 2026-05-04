 🔐 SOC Log Monitoring System

A **mini Security Operations Center (SOC) / SIEM-style project** built using **Flask, MongoDB, and Python**.
This system collects logs, detects suspicious activities, and displays alerts through a dashboard.

---

 🚀 Features

📥 **Log Ingestion**

  * Receives logs via API (`/log`)
  * Stores logs in MongoDB

📊 **Dashboard**

  * Total logs, alerts, failed logins, unique IPs
  * Clean SOC-style UI

📋 **Logs Viewer**

  * Displays recent logs
  * Delete individual logs
  * Delete all logs

🚨 **Alert System**

  * Detects brute-force login attempts
  * Severity levels:

    * 🔴 High
    * 🟡 Medium
    * 🟢 Low

🛠️ **Admin Controls**

  * Delete all alerts
  * Delete specific alerts
  * Confirmation popups for safety

🌐 **Auto Refresh**

  * Real-time-like updates using auto-refresh

---

🧠 Detection Logic

The system currently detects:

🔐 Brute Force Attack

* Multiple failed login attempts from same IP
* Severity based on number of attempts:

  * 2 → Low
  * 3–4 → Medium
  * 5+ → High

---

🏗️ Tech Stack

* **Backend:** Flask (Python)
* **Database:** MongoDB
* **Frontend:** HTML, CSS (SOC dark theme)
* **Other:** Jinja2 Templates

---

📁 Project Structure

```
soc-log-monitor/
│
├── app.py
├── detector.py
├── generator.py
├── requirements.txt
│
├── templates/
│   ├── dashboard.html
│   ├── logs.html
│   └── alerts.html
```

---

⚙️ Installation & Setup

1️⃣ Clone the repo

```
git clone https://github.com/your-username/soc-log-monitor.git
cd soc-log-monitor
```

2️⃣ Install dependencies

```
pip install -r requirements.txt
```

3️⃣ Run the server

```
python3 app.py
```

4️⃣ Run log generator (optional)

```
python3 generator.py
```

---

🌐 Access the App

* Dashboard → `http://127.0.0.1:5000/`
* Logs → `http://127.0.0.1:5000/logs`
* Alerts → `http://127.0.0.1:5000/alerts`

---

⚠️ Notes

* Uses **MongoDB (local or Atlas)**
* For deployment, replace:

```
mongodb://localhost:27017/
```

with your MongoDB Atlas connection string

---


🚀 Future Improvements

* 🔐 Admin authentication (login system)
* 🌍 IP geolocation map
* 📈 Advanced analytics & graphs
* ⚡ Real-time alerts using WebSockets
* 📤 Export logs (CSV/JSON)

---

🎯 Purpose

This project demonstrates:

* Backend development skills
* Log analysis & security concepts
* Building a mini SIEM system
* Full-stack integration

---

👨‍💻 Author

 Sadath Shah**

---

⭐ If you like this project

Give it a ⭐ on GitHub and feel free to improve it!
