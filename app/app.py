from flask import Flask, render_template
import tailer
import threading
import time

app = Flask(__name__)

LOG_FILE = "/root/cyber-projects/syscall-threat-hunter/syscalls.log"
latest_lines = []

def follow_log():
    global latest_lines
    while True:
        try:
            lines = tailer.tail(open(LOG_FILE, "r"), 20)
            latest_lines = lines
        except:
            latest_lines = ["⚠️ No data yet..."]
        time.sleep(1)

@app.route("/")
def index():
    return render_template("index.html", events=latest_lines)

if __name__ == "__main__":
    t = threading.Thread(target=follow_log, daemon=True)
    t.start()
    print("🚀 Flask dashboard running on http://127.0.0.1:8099")
    app.run(host="0.0.0.0", port=8099)
