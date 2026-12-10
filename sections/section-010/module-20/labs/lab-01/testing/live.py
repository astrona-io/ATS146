# Live checks for ats-146-lab-010-02-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.

def network_entry(data, network):
    return ((data.get('NetworkSettings') or {}).get('Networks') or {}).get(network)

if wants('network'):
    assert exists('network', 'deepspace-146'), 'Missing network deepspace-146'
    network = inspect('network', 'deepspace-146')
    assert network.get('driver') == 'bridge', 'deepspace-146 must be a bridge network'
    subnets = [(item.get('subnet'), item.get('gateway')) for item in network.get('subnets') or []]
    assert subnets == [('10.146.0.0/24', '10.146.0.1')], 'deepspace-146 must use the subnet 10.146.0.0/24 with the gateway 10.146.0.1'
    assert network.get('internal') is True, 'deepspace-146 must be an internal network'
    assert network.get('dns_enabled') is True, 'deepspace-146 must have DNS turned on'

if wants('cache'):
    assert exists('container', 'cargo-146'), 'Missing container cargo-146'
    cargo = inspect('container', 'cargo-146')
    assert cargo.get('State', {}).get('Running') is True, 'Container cargo-146 must be running'
    assert cargo.get('ImageName') == 'docker.io/valkey/valkey:9.2.1-alpine', 'cargo-146 must run docker.io/valkey/valkey:9.2.1-alpine'
    entry = network_entry(cargo, 'deepspace-146')
    assert entry, 'cargo-146 must be on the network deepspace-146'
    assert entry.get('IPAddress') == '10.146.0.10', 'cargo-146 must have the address 10.146.0.10 on deepspace-146'
    assert 'cache-146' in (entry.get('Aliases') or []), 'cargo-146 must have the extra name cache-146 on deepspace-146'
    assert not (cargo.get('HostConfig') or {}).get('PortBindings'), 'cargo-146 must not publish a port on the host'

if wants('by-alias'):
    assert exists('container', 'bridge-146'), 'Missing container bridge-146'
    bridge = inspect('container', 'bridge-146')
    assert bridge.get('State', {}).get('Running') is True, 'Container bridge-146 must be running'
    assert bridge.get('ImageName') == 'docker.io/library/busybox:1.37.0', 'bridge-146 must run docker.io/library/busybox:1.37.0'
    assert network_entry(bridge, 'deepspace-146'), 'bridge-146 must be on the network deepspace-146'
    reach = podman('exec', 'bridge-146', 'nc', '-z', '-w', '3', 'cache-146', '6379', success=False)
    assert reach.returncode == 0, 'bridge-146 cannot reach cache-146 on port 6379'
