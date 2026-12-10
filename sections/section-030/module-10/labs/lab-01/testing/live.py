# Live checks for ats-146-lab-030-01-01. Runs inside testing/check.py.
# Each block first needs the learner's object, so the untouched lab fails.

def pod_id():
    assert exists('pod', 'outpost-146'), 'Missing pod outpost-146'
    return inspect('pod', 'outpost-146').get('Id')

def member(name, image, identifier):
    assert exists('container', name), 'Missing container ' + name
    data = inspect('container', name)
    assert data.get('State', {}).get('Running') is True, f'Container {name} must be running'
    assert data.get('ImageName') == image, f'{name} must run {image}'
    assert data.get('Pod') == identifier, f'{name} must be in the pod outpost-146'
    return data

def members():
    identifier = pod_id()
    member('beacon-146', 'docker.io/valkey/valkey:9.2.1-alpine', identifier)
    member('probe-146', 'docker.io/library/busybox:1.37.0', identifier)

if wants('pod'):
    assert exists('pod', 'outpost-146'), 'Missing pod outpost-146'
    pod = inspect('pod', 'outpost-146')
    assert pod.get('State') == 'Running', 'Pod outpost-146 must be running'
    shared = sorted(pod.get('SharedNamespaces') or [])
    assert shared == ['ipc', 'net', 'pid', 'uts'], 'Pod outpost-146 must share exactly the ipc, net, pid and uts namespaces'

if wants('members'):
    members()

if wants('shared'):
    members()
    processes = podman('exec', 'probe-146', 'ps', '-o', 'comm', success=False)
    assert 'valkey-server' in processes.stdout.split(), 'probe-146 does not see the valkey-server process'
    answer = podman('exec', 'probe-146', 'sh', '-c', 'printf "PING\\r\\n" | nc -w 2 127.0.0.1 6379', success=False)
    assert '+PONG' in answer.stdout, 'probe-146 does not reach Valkey at 127.0.0.1:6379'
