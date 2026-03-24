# multi-server-ssh-executor

A Python CLI that reads a JSON host list and runs the same SSH command against all of them concurrently, printing grouped results per host.

## Key features

- Parallel execution with ThreadPoolExecutor
- Supports optional per-host user field
- Captures stdout, stderr, and exit code for each target

## Project structure

- `main.py` — Main concurrency and SSH execution logic
- `requirements.txt` — Dependency file (empty; standard library only)

## Requirements

- Python 3.9+
- ssh client available locally
- Key-based or non-interactive auth because BatchMode is enabled

## Setup

```bash
git clone https://github.com/biprajit007/multi-server-ssh-executor.git
cd multi-server-ssh-executor
```

## Usage

### hosts.json

```bash
[{"host":"192.168.1.10","user":"ubuntu"},{"host":"192.168.1.11"}]
```

### Run a command

```bash
python3 main.py hosts.json "uname -a"
```

## Safety notes

- BatchMode disables password prompts, which is good for automation but requires working SSH keys.
- Running the same command on many hosts amplifies mistakes. Start with read-only commands.

## Limitations / next improvements

- No per-host port option, timeout setting, or retry logic
- Output is plain text rather than JSON
