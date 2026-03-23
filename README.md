# Multi-Server SSH Executor

Concurrent SSH command runner with aggregated output.

## Features
- Runs one command across many hosts
- Threaded concurrency
- JSON inventory file
- No heavy dependencies

## Usage
```bash
cp hosts.json.example hosts.json
python3 main.py hosts.json "hostname"
```

## Disclaimer
Requires SSH connectivity and appropriate keys/permissions.
