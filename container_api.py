import docker
from flask import Flask, Response
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
client = docker.from_env()

CONTAINER_NAME_METRIC = Gauge(
    'coolify_container_name',
    'Coolify container name and status',
    ['name', 'id']
)

@app.route('/metrics')
def metrics():
    containers = client.containers.list(all=True)
    CONTAINER_NAME_METRIC.clear()
    for c in containers:
        CONTAINER_NAME_METRIC.labels(name=c.name, id=c.short_id).set(1)
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.route('/health')
def health():
    return {'status': 'ok'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)