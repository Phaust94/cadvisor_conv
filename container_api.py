import docker
from flask import Flask, jsonify

app = Flask(__name__)
client = docker.from_env()

@app.route('/name/<container_id>')
def get_name(container_id):
    try:
        container = client.containers.get(container_id)
        return jsonify({
            'short_id': container.short_id,
            'name': container.name,
            'status': container.status,
            'image': container.image.tags[0] if container.image.tags else container.image.short_id
        })
    except docker.errors.NotFound:
        return jsonify({'error': f'Container {container_id} not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/containers')
def list_containers():
    containers = client.containers.list(all=True)
    return jsonify([
        {
            'short_id': c.short_id,
            'name': c.name,
            'status': c.status
        }
        for c in containers
    ])

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)