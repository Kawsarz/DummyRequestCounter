import os, redis
from flask import Flask
from datetime import datetime

app = Flask(__name__)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
_raw_port = os.getenv("REDIS_PORT", "6379")
try:
    # handle cases like "tcp://172.17.0.2:6379"
    if isinstance(_raw_port, str) and "://" in _raw_port:
        _raw_port = _raw_port.split("://", 1)[-1].split(":")[-1]
    REDIS_PORT = int(_raw_port)
except Exception:
    REDIS_PORT = 6379

LOG_PATH = os.getenv("LOG_PATH", "/var/log/app/app.log")
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

@app.route("/")
def index():
    count = r.incr("counter")
    msg = f"{datetime.utcnow().isoformat()} - Count: {count}\n"
    try:
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        with open(LOG_PATH, "a") as f:
            f.write(msg)
    except Exception as e:
        # fall back to stdout if we can’t write
        print(f"[log-fallback] {msg.strip()} ({e})")
    return f"Hello — request number {count}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
