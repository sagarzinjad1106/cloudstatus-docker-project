
from flask import Flask, render_template, jsonify
import random
import time
import os

app = Flask(__name__)

start_time = time.time()


def get_server_metrics():
    return {
        "cpu": round(random.uniform(20, 75), 1),
        "memory": round(random.uniform(30, 80), 1),
        "disk": round(random.uniform(25, 65), 1)
    }


@app.route("/")
def dashboard():
    metrics = get_server_metrics()

    return render_template(
        "index.html",
        metrics=metrics,
        uptime=int(time.time() - start_time)
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "CloudStatus",
        "message": "Application is running successfully"
    }), 200


@app.route("/api/status")
def api_status():
    return jsonify({
        "server": "CloudStatus-Server",
        "status": "Healthy",
        "metrics": get_server_metrics(),
        "uptime_seconds": int(time.time() - start_time)
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
