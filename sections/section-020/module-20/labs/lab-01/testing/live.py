# Live checks for ats-146-lab-020-02-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.
import re

def running(name, image, mode):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('State', {}).get('Running') is True, f'Container {name} must be running'
    assert data.get('ImageName') == image, f'{name} must run {image}'
    assert (data.get('HostConfig') or {}).get('NetworkMode') == mode, f'{name} must use the network mode {mode}'
    return data

def bindings(data):
    return (data.get('HostConfig') or {}).get('PortBindings') or {}

def holders(protocol, port):
    """Programs that hold a listening socket on the host port, as ss shows them."""
    flag = '-Htlnp' if protocol == 'tcp' else '-Hulnp'
    lines = command(['sudo', '-n', 'ss', flag, f'sport = :{port}'], success=False).stdout.splitlines()
    names = []
    for line in lines:
        names.extend(re.findall(r'\(\("([^"]+)"', line))
    return names

def page(port):
    answer = as_user(['curl', '-fsS', '--max-time', '5', f'http://127.0.0.1:{port}/'], success=False)
    return answer.returncode == 0 and 'Welcome to nginx' in answer.stdout

if wants('pasta'):
    relay = running('relay-146', 'docker.io/library/nginx:1.30.8-alpine', 'pasta')
    ports = bindings(relay)
    assert set(ports) == {'80/tcp'}, 'relay-146 must publish container port 80 only'
    assert [(b.get('HostIp'), b.get('HostPort')) for b in ports['80/tcp']] == [('127.0.0.1', '8146')], 'relay-146 must publish port 80 on 127.0.0.1:8146'
    assert page(8146), 'http://127.0.0.1:8146 does not answer with the nginx page'
    owners = holders('tcp', 8146)
    assert owners and all(name.startswith('pasta') for name in owners), 'Host port 8146 must be held by pasta'

if wants('bridge'):
    beacon = running('beacon-146', 'docker.io/library/nginx:1.30.8-alpine', 'bridge')
    assert 'starfleet-146' in ((beacon.get('NetworkSettings') or {}).get('Networks') or {}), 'beacon-146 must be on the network starfleet-146'
    ports = bindings(beacon)
    assert set(ports) == {'80/tcp'}, 'beacon-146 must publish container port 80 only'
    assert [b.get('HostPort') for b in ports['80/tcp']] == ['8246'], 'beacon-146 must publish port 80 on host port 8246'
    assert all(b.get('HostIp', '') in ('', '0.0.0.0') for b in ports['80/tcp']), 'Host port 8246 must listen on every host address'
    assert page(8246), 'http://127.0.0.1:8246 does not answer with the nginx page'
    assert holders('tcp', 8246) == ['rootlessport'], 'Host port 8246 must be held by rootlessport'

if wants('udp'):
    probe = running('probe-146', 'docker.io/library/busybox:1.37.0', 'pasta')
    ports = bindings(probe)
    assert set(ports) == {'5146/udp'}, 'probe-146 must publish UDP port 5146 only'
    assert [b.get('HostPort') for b in ports['5146/udp']] == ['5146'], 'probe-146 must publish UDP port 5146 on host port 5146'
    owners = holders('udp', 5146)
    assert owners and all(name.startswith('pasta') for name in owners), 'Host UDP port 5146 must be held by pasta'

if wants('file'):
    saved = user_file('forwarders-146.txt').strip().splitlines()
    assert saved, 'Missing or empty file forwarders-146.txt'
    expected = []
    for port in (8146, 8246):
        owners = holders('tcp', port)
        assert owners, f'No program listens on host port {port}'
        expected.append(f'{port} {owners[0]}')
    found = [' '.join(line.split()) for line in saved if line.strip()]
    assert found == expected, 'forwarders-146.txt must hold the lines: ' + ' / '.join(expected) + '; found: ' + ' / '.join(found)
