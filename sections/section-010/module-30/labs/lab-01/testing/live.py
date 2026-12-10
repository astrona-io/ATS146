# Live checks for ats-146-lab-010-03-01. Runs inside testing/check.py.
# The setup leaves three faults; each block fails until its fault is fixed.

def networks_of(data):
    return set((data.get('NetworkSettings') or {}).get('Networks') or {})

def running(name, image):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('State', {}).get('Running') is True, f'Container {name} must be running'
    assert data.get('ImageName') == image, f'{name} must run {image}'
    return data

def dns_network():
    assert exists('network', 'starfleet-146'), 'Missing network starfleet-146'
    network = inspect('network', 'starfleet-146')
    assert network.get('dns_enabled') is True, 'starfleet-146 must have DNS turned on'

if wants('dns'):
    dns_network()
    cargo = running('cargo-146', 'docker.io/valkey/valkey:9.2.1-alpine')
    assert 'starfleet-146' in networks_of(cargo), 'cargo-146 must be on the network starfleet-146'

if wants('by-name'):
    dns_network()
    bridge = running('bridge-146', 'docker.io/library/busybox:1.37.0')
    assert 'starfleet-146' in networks_of(bridge), 'bridge-146 must be on the network starfleet-146'
    reach = podman('exec', 'bridge-146', 'nc', '-z', '-w', '3', 'cargo-146', '6379', success=False)
    assert reach.returncode == 0, 'bridge-146 cannot reach cargo-146 by name on port 6379'

if wants('published'):
    web = running('web-146', 'docker.io/library/nginx:1.30.8-alpine')
    bindings = (web.get('HostConfig') or {}).get('PortBindings') or {}
    assert set(bindings) == {'80/tcp'}, 'web-146 must publish container port 80 and no other port'
    hosts = [(b.get('HostIp'), b.get('HostPort')) for b in bindings['80/tcp']]
    assert hosts == [('127.0.0.1', '8146')], 'web-146 must publish container port 80 on 127.0.0.1:8146'
    page = as_user(['curl', '-fsS', '--max-time', '5', 'http://127.0.0.1:8146/'], success=False)
    assert page.returncode == 0 and 'Welcome to nginx' in page.stdout, 'http://127.0.0.1:8146 does not answer with the nginx page'
