#!/usr/bin/env python3
import concurrent.futures, json, subprocess, sys
from pathlib import Path

def run_host(item, command):
    host = item['host']
    user = item.get('user', '')
    target = f"{user+'@' if user else ''}{host}"
    proc = subprocess.run(['ssh', '-o', 'BatchMode=yes', target, command], capture_output=True, text=True)
    return {'target': target, 'code': proc.returncode, 'stdout': proc.stdout.strip(), 'stderr': proc.stderr.strip()}

def main():
    if len(sys.argv) < 3:
        print('Usage: main.py hosts.json "command"'); sys.exit(1)
    hosts = json.loads(Path(sys.argv[1]).read_text())
    command = sys.argv[2]
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(8, len(hosts))) as ex:
        for result in ex.map(lambda h: run_host(h, command), hosts):
            print(f"=== {result['target']} ({result['code']}) ===")
            if result['stdout']: print(result['stdout'])
            if result['stderr']: print(result['stderr'], file=sys.stderr)
if __name__ == '__main__': main()
