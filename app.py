from flask import Flask, request
from datetime import datetime
import os

app = Flask(__name__)

LOG_FILE = "ip_log.txt"

def save_ip(ip):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {ip}\n")

@app.route("/")
def home():
    ip = request.remote_addr
    save_ip(ip)

    return f"""
    <h1>Strona działa 😄</h1>
    <p>Twoje IP: {ip}</p>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)