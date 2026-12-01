# Live checks for ats-146-lab-010-02-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.

def networks_of(data):
    return set((data.get('NetworkSettings') or {}).get('Networks') or {})

def running(name, image):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('State', {}).get('Running') is True, f'Container {name} must be running'
    assert data.get('ImageName') == image, f'{name} must run {image}'
    assert 'starfleet-146' in networks_of(data), f'{name} must be on the network starfleet-146'
    return data

if wants('published'):
    bridge = running('bridge-146', 'docker.io/library/nginx:1.30.8-alpine')
    bindings = (bridge.get('HostConfig') or {}).get('PortBindings') or {}
    ports = [b.get('HostPort') for b in bindings.get('80/tcp') or []]
    assert ports == ['8146'], 'bridge-146 must publish container port 80 on host port 8146'
    assert all(b.get('HostIp', '') in ('', '0.0.0.0') for b in bindings['80/tcp']), 'Host port 8146 must listen on every host address'
    assert set(bindings) == {'80/tcp'}, 'bridge-146 must publish only port 80'
    page = as_user(['curl', '-fsS', '--max-time', '5', 'http://127.0.0.1:8146/'], success=False)
    assert page.returncode == 0 and 'Welcome to nginx' in page.stdout, 'http://localhost:8146 does not answer with the nginx page'

if wants('private'):
    beacon = running('beacon-146', 'docker.io/valkey/valkey:9.2.1-alpine')
    assert not (beacon.get('HostConfig') or {}).get('PortBindings'), 'beacon-146 must not publish any port on the host'
    answer = podman('run', '--rm', '--network', 'starfleet-146', 'docker.io/valkey/valkey:9.2.1-alpine',
                    'valkey-cli', '-h', 'beacon-146', 'ping', success=False, timeout=60)
    assert answer.stdout.strip() == 'PONG', 'beacon-146 does not answer by name on starfleet-146'

if wants('port-file'):
    assert exists('container', 'bridge-146'), 'Missing container bridge-146'
    saved = user_file('ports-146.txt').strip()
    actual = podman('port', 'bridge-146').stdout.strip()
    assert actual, 'bridge-146 publishes no port'
    assert saved == actual, 'ports-146.txt does not hold the output of podman port bridge-146'
