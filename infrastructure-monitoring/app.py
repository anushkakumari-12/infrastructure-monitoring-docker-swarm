
from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
import time

app = Flask(__name__)
metrics = PrometheusMetrics(app, path="/metrics")


@app.route("/")
def home():
    return """
    <h1>Infrastructure Monitoring Simulator</h1>
    <h2>Server Status: ONLINE</h2>
    <p>Welcome to our DevOps project!</p>
    <p>This application will help us simulate server monitoring
    and automatic scaling.</p>
    """


@app.route("/cpu")
def cpu_load():
    start = time.time()
    duration = 60

    while time.time() - start < duration:
        sum(i * i for i in range(10000))

    return "CPU load test completed!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

