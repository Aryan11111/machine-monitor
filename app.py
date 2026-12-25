import os
from flask import Flask, render_template
from db import connect, get_latest, get_recent_alarms

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "readings.db")

app = Flask(__name__)

@app.route("/")
def dashboard():
    conn = connect(DB_FILE)
    latest = get_latest(conn)
    alarms = get_recent_alarms(conn, 10)
    conn.close()
    return render_template("dashboard.html", latest=latest, alarms=alarms)


if __name__ == "__main__":
    app.run(debug=True)