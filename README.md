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

## Installation and Setup

### Prerequisites

- Python 3.10 or a compatible version
- MongoDB running locally or an accessible MongoDB Atlas deployment
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sadath-shah/soc-log-monitor.git
cd soc-log-monitor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MongoDB

Ensure MongoDB is running and that the application's configured connection string points to your database.

For local development, the connection may use a local MongoDB URI. For Atlas, configure the appropriate connection string using environment variables or the configuration mechanism supported by the application.

Do not commit database credentials or secrets to GitHub.

### 5. Start the application

```bash
python3 app.py
```

### 6. Open the dashboard

Visit the local URL shown by the Flask application. If it uses the default port, the dashboard should be available at:

- Dashboard: `http://127.0.0.1:5000/`
- Logs: `http://127.0.0.1:5000/logs`
- Alerts: `http://127.0.0.1:5000/alerts`

### 7. Generate sample logs

In a separate terminal, activate the virtual environment and run:

```bash
python3 generator.py
```

Use this step only if the generator is configured to submit logs to your running application.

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
