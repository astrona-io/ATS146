# Live checks for ats-146-lab-030-02-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.

def member(name, image, pod_id):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('State', {}).get('Running') is True, f'Container {name} must be running'
    assert data.get('ImageName') == image, f'{name} must run {image}'
    assert data.get('Pod') == pod_id, f'{name} must be in the pod starfleet-146'
    return data

def pod_id():
    assert exists('pod', 'starfleet-146'), 'Missing pod starfleet-146'
    return inspect('pod', 'starfleet-146').get('Id')

if wants('pod'):
    assert exists('pod', 'starfleet-146'), 'Missing pod starfleet-146'
    pod = inspect('pod', 'starfleet-146')
    assert pod.get('State') == 'Running', 'Pod starfleet-146 must be running'
    bindings = ((pod.get('InfraConfig') or {}).get('PortBindings') or {})
    ports = [b.get('HostPort') for b in bindings.get('80/tcp') or []]
    assert ports == ['8146'], 'Pod starfleet-146 must publish port 80 on host port 8146'
    assert list(bindings) == ['80/tcp'], 'Pod starfleet-146 must publish port 80 only'
    page = as_user(['curl', '-fsS', '--max-time', '5', 'http://127.0.0.1:8146/'], success=False)
    assert page.returncode == 0 and 'Welcome to nginx' in page.stdout, 'http://localhost:8146 does not answer with the nginx page'

if wants('members'):
    identifier = pod_id()
    member('bridge-146', 'docker.io/library/nginx:1.30.8-alpine', identifier)
    member('beacon-146', 'docker.io/valkey/valkey:9.2.1-alpine', identifier)

if wants('localhost'):
    identifier = pod_id()
    member('bridge-146', 'docker.io/library/nginx:1.30.8-alpine', identifier)
    member('beacon-146', 'docker.io/valkey/valkey:9.2.1-alpine', identifier)
    answer = podman('exec', 'bridge-146', 'sh', '-c', 'printf "PING\\r\\n" | nc -w 2 127.0.0.1 6379', success=False)
    assert '+PONG' in answer.stdout, 'bridge-146 does not reach Valkey at 127.0.0.1:6379'
