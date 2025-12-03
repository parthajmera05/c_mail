# open_tracker.py
from flask import Flask, request, send_file
from datetime import datetime
import csv
import os

app = Flask(__name__)

LOG_FILE = "open_log.csv"
TRACKING_IMAGE = "parth_banner.png"   # your banner image file

# Ensure open_log.csv has header
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "rid", "ip", "user_agent"])

@app.route("/open")
def open_tracker():
    rid = request.args.get("rid", "UNKNOWN")
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ua = request.headers.get("User-Agent", "")

    # Log the open
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.utcnow().isoformat(), rid, ip, ua])

    # Serve your banner image
    if not os.path.exists(TRACKING_IMAGE):
        return "Image not found", 404

    return send_file(
        TRACKING_IMAGE,
        mimetype="image/png",   # change to image/jpeg if JPG
        as_attachment=False
    )

if __name__ == "__main__":
    # Locally: http://localhost:5000/open?rid=test
    app.run(host="0.0.0.0", port=5000)
