
import time
import subprocess
import requests

# Configuration
PROMETHEUS_URL = "http://127.0.0.1:9090/api/v1/query"
SERVICE_NAME = "monitor_flask-app"

MIN_REPLICAS = 2
MAX_REPLICAS = 5

SCALE_UP_THRESHOLD = 25
SCALE_DOWN_THRESHOLD = 10

CHECK_INTERVAL = 15
COOLDOWN = 60

high_cpu_count = 0
low_cpu_count = 0
last_scaling_time = 0


# Get CPU usage from Prometheus
def get_cpu_usage():
    query = (
        'sum(rate(container_cpu_usage_seconds_total'
        '{container_label_com_docker_swarm_service_name="'
        + SERVICE_NAME + '"}[1m])) * 100'
    )

    response = requests.get(
        PROMETHEUS_URL,
        params={"query": query},
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    if not data["data"]["result"]:
        raise ValueError("CPU metrics not available")

    return float(data["data"]["result"][0]["value"][1])


# Get desired replica count accurately from Docker Swarm
def get_current_replicas():
    result = subprocess.run(
        [
            "docker", "service", "inspect",
            SERVICE_NAME,
            "--format",
            "{{.Spec.Mode.Replicated.Replicas}}"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    value = result.stdout.strip()

    if not value:
        raise ValueError("Swarm service not found")

    return int(value)


# Scale Docker Swarm service
def scale_service(replicas):
    subprocess.run(
        [
            "docker", "service", "scale",
            f"{SERVICE_NAME}={replicas}"
        ],
        check=True
    )


# Main program
print("================================", flush=True)
print(" INFRASTRUCTURE AUTO SCALER", flush=True)
print("================================", flush=True)

print("Monitoring:", SERVICE_NAME, flush=True)
print("Minimum replicas:", MIN_REPLICAS, flush=True)
print("Maximum replicas:", MAX_REPLICAS, flush=True)
print("Scale-up threshold:", SCALE_UP_THRESHOLD, "%", flush=True)
print("Scale-down threshold:", SCALE_DOWN_THRESHOLD, "%", flush=True)

while True:
    try:
        cpu = get_cpu_usage()
        replicas = get_current_replicas()

        print(f"\nCPU Usage: {cpu:.2f}%", flush=True)
        print(f"Current Replicas: {replicas}", flush=True)

        now = time.time()

        if now - last_scaling_time < COOLDOWN:
            print("Cooldown active.", flush=True)

        else:
            if cpu > SCALE_UP_THRESHOLD:
                high_cpu_count += 1
                low_cpu_count = 0

            elif cpu < SCALE_DOWN_THRESHOLD:
                low_cpu_count += 1
                high_cpu_count = 0

            else:
                high_cpu_count = 0
                low_cpu_count = 0

            # Scale UP after 2 consecutive high CPU readings
            if high_cpu_count >= 2 and replicas < MAX_REPLICAS:
                print("High CPU! Scaling UP.", flush=True)

                scale_service(replicas + 1)

                last_scaling_time = now
                high_cpu_count = 0
                low_cpu_count = 0

            # Scale DOWN after 3 consecutive low CPU readings
            elif low_cpu_count >= 3 and replicas > MIN_REPLICAS:
                print("Low CPU! Scaling DOWN.", flush=True)

                scale_service(replicas - 1)

                last_scaling_time = now
                high_cpu_count = 0
                low_cpu_count = 0

            else:
                print("No scaling required.", flush=True)

    except Exception as error:
        print("Controller error:", error, flush=True)

    time.sleep(CHECK_INTERVAL)

