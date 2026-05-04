
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from detector import detect_bruteforce
from flask import redirect, request


app = Flask(__name__)


client = MongoClient("mongodb://localhost:27017/")
db = client["log_monitor"]




@app.route('/log', methods=['POST'])
def receive_log():
    data = request.json

    db.logs.insert_one(data)

    
    detect_bruteforce(db, data)

    return jsonify({"message": "Log stored"}), 200


@app.route('/logs')
def view_logs():
    logs = list(db.logs.find().sort("_id", -1).limit(50))
    return render_template("logs.html", logs=logs)

@app.route('/alerts')
def view_alerts():
    alerts = list(db.alerts.find().sort("_id", -1).limit(50))

    
    high = db.alerts.count_documents({"severity": "high"})
    medium = db.alerts.count_documents({"severity": "medium"})
    low = db.alerts.count_documents({"severity": "low"})

    return render_template("alerts.html",
        alerts=alerts,
        high=high,
        medium=medium,
        low=low
    )

@app.route('/')
def dashboard():
    total_logs = db.logs.count_documents({})
    total_alerts = db.alerts.count_documents({})
    failed_logins = db.logs.count_documents({"event": "failed_login"})
    unique_ips = len(db.logs.distinct("ip"))

    recent_failed = list(db.logs.find(
        {"event": "failed_login"}
    ).sort("_id", -1).limit(10))

    times = [log.get("timestamp") for log in recent_failed][::-1]

    return render_template("dashboard.html",
        total_logs=total_logs,
        total_alerts=total_alerts,
        failed_logins=failed_logins,
        unique_ips=unique_ips,
        times=times
    )



@app.route('/delete_logs', methods=['POST'])
def delete_logs():
    db.logs.delete_many({})
    return redirect('/logs')


@app.route('/delete_alerts', methods=['POST'])
def delete_alerts():
    db.alerts.delete_many({})
    return redirect('/alerts')


@app.route('/delete_log/<id>', methods=['POST'])
def delete_log(id):
    from bson.objectid import ObjectId
    db.logs.delete_one({"_id": ObjectId(id)})
    return redirect('/logs')

@app.route('/delete_alert/<id>', methods=['POST'])
def delete_alert(id):
    from bson.objectid import ObjectId
    db.alerts.delete_one({"_id": ObjectId(id)})
    return redirect('/alerts')


if __name__ == '__main__':
    app.run(debug=True)
    
