import subprocess

# Starts Grafana (http://localhost:3000) and MySQL in Docker, and waits until they are ready
subprocess.run(["docker", "compose", "up", "-d", "--wait"], check=True)
