"""Control the existing A6000 Harbor batch; credentials remain in SSH/memfd."""
import argparse
import json
import os
from pathlib import Path
import runpy
import shlex
import subprocess
import sys
import time
import uuid
from urllib.request import urlopen


REMOTE = r'''
import json, os, shutil, subprocess, sys, tempfile
from datetime import datetime, timezone
from pathlib import Path
payload = json.load(sys.stdin)
root = Path('/home/syy/路由')
os.chdir(root)
fd = os.memfd_create('modelrouter-credentials', 0)
os.write(fd, json.dumps(payload.pop('credentials')).encode())
os.fchmod(fd, 0o600)
env = dict(os.environ, EXTERNAL_TEXT_MODEL_CONFIG=f'/proc/{os.getpid()}/fd/{fd}',
           PYTHONPATH=str(root / 'our-project/code/src'),
           MODELROUTER_DOCKER_GC=payload['docker_gc'],
           DOCKER_HOST='unix:///home/syy/路由/.runtime/docker-vm/docker.sock',
           LITELLM_LOCAL_MODEL_COST_MAP='true', HF_HUB_OFFLINE='1',
           OMP_NUM_THREADS=str(payload['router_threads']), HTTP_PROXY='http://127.0.0.1:17898',
           HTTPS_PROXY='http://127.0.0.1:17898', NO_PROXY='localhost,127.0.0.1')
os.environ.update(env)
from modelrouter.benchmark.rq1_batch import prepare
status = 0
for index, config_path in enumerate(payload['configs']):
    result, config = prepare(root / config_path, payload['revision'])
    (result / '.private').mkdir(parents=True, exist_ok=True)
    command = [str(root / '.runtime/benchmark-venv/bin/python'), '-m',
               'modelrouter.benchmark', 'rq1', config_path,
               '--source-revision', config['source_revision']]
    for model in payload['restored_providers']:
        command += ['--restored-provider', model]
    for task in payload['excluded_tasks']:
        command += ['--exclude-task', task]
    for task in payload['tasks']:
        command += ['--task', task]
    for strategy in payload['strategies']:
        command += ['--strategy', strategy]
    for unit in payload['units']:
        command += ['--unit', unit]
    if payload['router_workers'] is not None:
        command += ['--router-workers', str(payload['router_workers'])]
    if payload['fixed_workers'] is not None:
        command += ['--fixed-workers', str(payload['fixed_workers'])]
    export = Path(tempfile.mkdtemp(prefix='rq1-watch-export.', dir=root / '.runtime'))
    def observe(pid):
        return subprocess.Popen(command + ['--watch-pids', str(pid), '--watch-interval',
                                str(payload['watch_interval']), '--export-dir', str(export)], env=env)
    if index == 0 and payload['attach_pid']:
        print(json.dumps({'attached_controller_pid': payload['attach_pid'],
                          'run_id': config['run_id'], 'export_dir': str(export)}), flush=True)
        status = observe(payload['attach_pid']).wait()
        if status:
            sys.exit(status)
    if payload['recover_infrastructure']:
        command.append('--recover-infrastructure')
    if not (index == 0 and payload['attach_pid']) or payload['recover_infrastructure'] or payload['restored_providers']:
        (result / 'metrics').mkdir(exist_ok=True)
        if not (result / 'metrics/resource_observations.json').exists():
            (result / 'metrics/resource_observations.json').write_text(json.dumps({
                'sampled_at': datetime.now(timezone.utc).isoformat(),
                'gpu': subprocess.check_output(['nvidia-smi', '--query-gpu=memory.used,utilization.gpu', '--format=csv'], text=True),
                'memory': subprocess.check_output(['free', '-b'], text=True),
                'resources': config['resources']}))
        with (result / '.private/controller.log').open('a') as output:
            runner = subprocess.Popen(command, env=env, stdout=output, stderr=subprocess.STDOUT)
            print(json.dumps({'run_id': config['run_id'], 'controller_pid': runner.pid,
                              'credential_holder_pid': os.getpid(),
                              'watch_interval_sec': payload['watch_interval'],
                              'export_dir': str(export)}), flush=True)
            observer = observe(runner.pid)
            status = runner.wait()
            output.write(json.dumps({'controller_pid': runner.pid, 'exit_code': status}) + '\n')
            observer_status = observer.wait()
            status = status or observer_status
    shutil.rmtree(export)
    if status:
        break
os.close(fd)
sys.exit(status)
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('configs', nargs='+', help='Existing batch JSON files, executed in order')
    parser.add_argument('--ssh-host', default='syy@10.16.15.202', help='SSH destination or configured alias')
    parser.add_argument('--attach-pid', type=int, help='Observe the first existing batch before continuing')
    parser.add_argument('--recover-infrastructure', action='store_true', help='Run the existing recovery for each selected batch')
    parser.add_argument('--restored-provider', action='append', default=[], help='Resume failures for an exact model ID after its account recovers')
    parser.add_argument('--exclude-task', action='append', default=[], help='Leave these tasks out of resumed batches')
    parser.add_argument('--task', action='append', default=[], help='Include a task in the batch command')
    parser.add_argument('--strategy', action='append', default=[], help='Include a strategy in the batch command')
    parser.add_argument('--unit', action='append', default=[], help='Include an exact existing task/strategy/seed unit ID')
    parser.add_argument('--watch-interval', type=int, default=30,
                        help='Seconds between observer snapshots; default 30 seconds')
    parser.add_argument('--router-workers', type=int, help='Router concurrency for this invocation')
    parser.add_argument('--fixed-workers', type=int, help='Fixed strategy concurrency for this invocation')
    parser.add_argument('--reuse-proxy', action='store_true', help='Use the existing remote 17898 forwarding')
    parser.add_argument('--proxy-for-pid', type=int, nargs='+', help='Reconnect the proxy; exit when all these existing batches end')
    parser.add_argument('--proxy-after-pid', type=int, help='Let the current local proxy finish before reconnecting')
    parser.add_argument('--proxy-worker', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[3]
    revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    with urlopen('http://127.0.0.1:19097/configs', timeout=5) as response:
        proxy_port = json.load(response)['mixed-port']
    command = ['ssh', '-i', str(Path.home() / '.ssh/id_ed25519_remote_server'),
               '-o', 'IdentitiesOnly=yes', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=8',
               '-o', 'ExitOnForwardFailure=yes', '-o', 'ServerAliveInterval=30',
               '-o', 'ServerAliveCountMax=3']
    if not args.attach_pid and not args.reuse_proxy:
        command += ['-R', f'127.0.0.1:17898:127.0.0.1:{proxy_port}']
    if args.proxy_for_pid:
        if not args.proxy_worker:
            config = json.loads((root / args.configs[0]).read_text())
            log = root / config['result_dir'] / '.private/controller.log'
            log.parent.mkdir(parents=True, exist_ok=True)
            with log.open('a') as output:
                process = subprocess.Popen([sys.executable, str(Path(__file__).resolve()),
                                            *sys.argv[1:], '--proxy-worker'],
                                           stdin=subprocess.DEVNULL, stdout=output,
                                           stderr=subprocess.STDOUT, start_new_session=True)
            print(json.dumps({'proxy_pid': process.pid, 'batch_pids': args.proxy_for_pid,
                              'local_proxy_port': proxy_port}))
            return
        if args.proxy_after_pid:
            while True:
                try:
                    os.kill(args.proxy_after_pid, 0)
                except ProcessLookupError:
                    break
                time.sleep(5)
        live = ' || '.join(f'test -d /proc/{pid}' for pid in args.proxy_for_pid)
        command += [args.ssh_host, f'while {live}; do sleep 1200; done']
        while True:
            started = time.monotonic()
            result = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, text=True)
            print(result.stdout, end='', flush=True)
            print(json.dumps({'proxy_exit_code': result.returncode,
                              'connection_wall_sec': time.monotonic() - started}), flush=True)
            if result.returncode != 255 or any(message in result.stdout for message in
                    ('Permission denied', 'Host key verification failed', 'UNPROTECTED PRIVATE KEY FILE',
                     'No user exists for uid')):
                raise SystemExit(result.returncode)
            time.sleep(5)
    remote = '/home/syy/路由/.runtime/benchmark-venv/bin/python -c ' + shlex.quote(REMOTE)
    plan = None
    configs = [json.loads((root / path).read_text()) for path in args.configs]
    threads = max(c['resources']['router_threads'] for c in configs)
    if not args.attach_pid or len(args.configs) > 1 or args.recover_infrastructure or args.restored_provider:
        resources = runpy.run_path(str(Path.home() / '.agents/skills/task-resources/scripts/task_resources.py'))
        history = Path(resources['DEFAULT_HISTORY']).expanduser()
        unit_strategies = {unit.rsplit('--', 2)[1] for unit in args.unit}
        selected = [[s for s in c['strategies'] if (not args.strategy or s['id'] in args.strategy)
                     and (not args.unit or s['id'] in unit_strategies)]
                    for c in configs]
        uses_cuda = any(s.get('checkpoint', {}).get('device') == 'cuda'
                        for group in selected for s in group)
        overrides = {'router': args.router_workers, 'fixed': args.fixed_workers}
        workers = max(overrides[s['stage']] if overrides[s['stage']] is not None
                      else c['concurrency'][s['stage']] for c, group in zip(configs, selected) for s in group)
        amount = len(args.unit) if args.unit else sum(len(args.task) * len(group) * len(c['seeds'])
                     for c, group in zip(configs, selected)) if args.task else len(configs)
        plan = resources['allocate']({
            'task': {'project': 'ModelRouter', 'tool': 'Harbor-RQ1', 'tool_version': revision,
                     'task_type': 'official-recovery' if args.recover_infrastructure or args.restored_provider else 'official-batch',
                     'workload': {'unit': 'requested_positions' if args.task or args.unit else 'batch_configs', 'amount': amount}},
            'candidates': [{'id': 'a6000-modelrouter', 'authorized': True, 'ready': True,
                'cwd': '/home/syy/路由', **({'gpu_index': 0} if uses_cuda else {}),
                'ssh': {'host': args.ssh_host,
                        'identity_file': str(Path.home() / '.ssh/id_ed25519_remote_server')},
                'profiles': [{'workers': workers, 'threads': threads, 'cpu_cores': None, 'memory_gib': None,
                              'variant': json.dumps({'configs': args.configs, 'tasks': args.task,
                                                     'strategies': args.strategy, 'units': args.unit}, sort_keys=True),
                              'argv': (['/home/syy/ai-serving/bin/a6000-run',
                                        '--owner', 'modelrouter-benchmark', '--model', 'ModelRouter',
                                        '--minimum-mib', '10240', '--preferred-mib', '12288',
                                        '--priority-class', 'benchmark', '--wait-timeout', 'inf', '--'] if uses_cuda else [])
                                       + ['/home/syy/路由/.runtime/benchmark-venv/bin/python', '-c', REMOTE]}]}]
        }, history)
        print(json.dumps({'task_resources': {k: plan.get(k) for k in
              ('status', 'reason', 'settings', 'budget', 'prediction', 'budget_fit', 'warnings')}}), flush=True)
        if plan['status'] != 'ready':
            raise SystemExit(2)
        marker = '__TASK_RESOURCES_RESULT_' + uuid.uuid4().hex + '__'
        resource_payload = {'plan': {k: plan[k] for k in
                            ('task', 'machine', 'cwd', 'argv', 'settings', 'stats_path', 'budget', 'warnings')},
                            'marker': marker}
        remote = resources['ssh_command'](plan['ssh'], '_execute', resource_payload)[-1]
    command += [args.ssh_host, remote]
    credentials = json.loads((Path.home() / '.agent-global/外部文本模型.local.json').read_text())
    result = subprocess.run(command, input=json.dumps({'configs': args.configs,
                            'attach_pid': args.attach_pid,
                            'recover_infrastructure': args.recover_infrastructure,
                            'restored_providers': args.restored_provider, 'excluded_tasks': args.exclude_task,
                            'tasks': args.task, 'strategies': args.strategy,
                            'units': args.unit,
                            'watch_interval': args.watch_interval,
                            'docker_gc': os.environ.get('MODELROUTER_DOCKER_GC', 'auto'),
                            'router_workers': args.router_workers,
                            'router_threads': threads,
                            'fixed_workers': args.fixed_workers,
                            'revision': revision, 'credentials': credentials}), text=True,
                            stderr=subprocess.PIPE if plan else None)
    code = result.returncode
    if plan:
        record = None
        for line in result.stderr.splitlines(keepends=True):
            if line.startswith(marker):
                record = json.loads(line[len(marker):])
            else:
                sys.stderr.write(line)
        if record is None:
            record = {'schema_version': 1, **plan['task'], 'machine': plan['machine'],
                      'settings': plan['settings'], 'budget': plan['budget'],
                      'finished_at_epoch': time.time(), 'status': 'remote_result_unknown',
                      'exit_code': None, 'duration_seconds': None,
                      'resource_anomalies': ['SSH did not return task completion statistics; do not automatically rerun']}
            code = code or 1
        print('task-resources result: ' + json.dumps(record, ensure_ascii=False), file=sys.stderr)
        try:
            resources['append_history'](history, record)
        except (OSError, ValueError) as exc:
            print(f'task-resources: actual task status={record["status"]}; history write failed: {exc}', file=sys.stderr)
            code = code or 1
    raise SystemExit(code)


if __name__ == '__main__':
    main()
