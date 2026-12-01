# Live checks for ats-146-lab-010-01-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.

def networks_of(data):
    return set((data.get('NetworkSettings') or {}).get('Networks') or {})

if wants('network'):
    assert exists('network', 'starfleet-146'), 'Missing network starfleet-146'
    network = inspect('network', 'starfleet-146')
    assert network.get('driver') == 'bridge', 'starfleet-146 must be a bridge network'
    assert network.get('dns_enabled') is True, 'starfleet-146 must have DNS turned on'

if wants('database'):
    assert exists('container', 'cargo-146'), 'Missing container cargo-146'
    cargo = inspect('container', 'cargo-146')
    assert cargo.get('State', {}).get('Running') is True, 'Container cargo-146 must be running'
    assert cargo.get('ImageName') == 'docker.io/library/postgres:18.7-alpine', 'cargo-146 must run docker.io/library/postgres:18.7-alpine'
    assert 'starfleet-146' in networks_of(cargo), 'cargo-146 must be on the network starfleet-146'
    assert 'POSTGRES_PASSWORD=orbit-146' in ((cargo.get('Config') or {}).get('Env') or []), 'cargo-146 must have POSTGRES_PASSWORD=orbit-146'
    assert not (cargo.get('HostConfig') or {}).get('PortBindings'), 'cargo-146 must not publish a port on the host'
    ready = podman('exec', 'cargo-146', 'pg_isready', '-h', 'localhost', success=False)
    assert ready.returncode == 0, 'The database in cargo-146 does not accept connections'

if wants('by-name'):
    assert exists('container', 'bridge-146'), 'Missing container bridge-146'
    bridge = inspect('container', 'bridge-146')
    assert bridge.get('State', {}).get('Running') is True, 'Container bridge-146 must be running'
    assert bridge.get('ImageName') == 'docker.io/library/busybox:1.37.0', 'bridge-146 must run docker.io/library/busybox:1.37.0'
    assert 'starfleet-146' in networks_of(bridge), 'bridge-146 must be on the network starfleet-146'
    env = (bridge.get('Config') or {}).get('Env') or []
    assert 'DB_HOST=cargo-146' in env, 'bridge-146 must have DB_HOST=cargo-146'
    reach = podman('exec', 'bridge-146', 'nc', '-z', '-w', '3', 'cargo-146', '5432', success=False)
    assert reach.returncode == 0, 'bridge-146 cannot reach cargo-146 by name on port 5432'
