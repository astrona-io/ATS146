# Live checks for ats-146-lab-030-03-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.
IMAGE = 'docker.io/library/busybox:1.37.0'

def pod_id():
    assert exists('pod', 'station-146'), 'Missing pod station-146'
    return inspect('pod', 'station-146').get('Id')

def mounts_status(data, name):
    volumes = [(m.get('Name'), m.get('Destination')) for m in data.get('Mounts') or [] if m.get('Type') == 'volume']
    assert ('status-146', '/data') in volumes, f'{name} must mount the volume status-146 at /data'

def init_type(data):
    """The --init-ctr value from the create command; podman inspect has no reliable field for it."""
    args = data.get('Config', {}).get('CreateCommand') or []
    for index, arg in enumerate(args):
        if arg == '--init-ctr' and index + 1 < len(args):
            return args[index + 1]
        if arg.startswith('--init-ctr='):
            return arg.split('=', 1)[1]
    return None

def member(name, identifier):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('ImageName') == IMAGE, f'{name} must run {IMAGE}'
    assert data.get('Pod') == identifier, f'{name} must be in the pod station-146'
    mounts_status(data, name)
    return data

if wants('pod'):
    assert exists('pod', 'station-146'), 'Missing pod station-146'
    pod = inspect('pod', 'station-146')
    assert pod.get('State') == 'Running', 'Pod station-146 must be running'
    infra = pod.get('InfraContainerID') or ''
    assert infra and inspect('container', infra).get('Name') == 'station-infra-146', 'The infra container of station-146 must be named station-infra-146'
    assert sorted(pod.get('SharedNamespaces') or []) == ['net'], 'Pod station-146 must share only the net namespace'
    assert pod.get('memory_limit') == 268435456, 'Pod station-146 must have a memory limit of 256m'
    assert pod.get('cpu_quota') == 50000 and pod.get('cpu_period') == 100000, 'Pod station-146 must be limited to 0.5 processors'

if wants('init'):
    init = member('init-146', pod_id())
    kind = init_type(init)
    assert kind is not None, 'init-146 must be an init container'
    assert kind == 'always', 'init-146 must run on every start of the pod'
    state = init.get('State') or {}
    assert state.get('Status') == 'exited' and state.get('ExitCode') == 0, 'init-146 must have run and exited with code 0'
    saved = user_file('.local/share/containers/storage/volumes/status-146/_data/status').strip()
    assert saved == 'ready', 'The volume status-146 must hold the file status with the text ready'

if wants('app'):
    cargo = member('cargo-146', pod_id())
    assert cargo.get('State', {}).get('Running') is True, 'Container cargo-146 must be running'
    assert init_type(cargo) is None, 'cargo-146 must be an application container, not an init container'
    answer = podman('exec', 'cargo-146', 'cat', '/data/status', success=False)
    assert answer.stdout.strip() == 'ready', 'cargo-146 does not read ready from /data/status'
