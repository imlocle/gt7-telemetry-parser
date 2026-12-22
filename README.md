# GT7 Telemetry Parser

A Python CLI that listens for UDP datagrams and writes each datagram to a binary file. The current implementation provides raw capture. Parsing and telemetry visualization are future work.

## Quick start

Use Python 3.12.7, as pinned in [`.python-version`](.python-version), and Make.

```sh
python3 -m venv .venv
make install
make check
make run
```

The default listener binds to all IPv4 interfaces on port `33740`. Capture files go to `data/captures/session_YYYYMMDD_HHMMSS/` with names such as `packet_000001.bin`. Use Ctrl+C to stop the listener.

| Option | Default | Description |
| --- | --- | --- |
| `--host` | `0.0.0.0` | Local IPv4 address to bind |
| `--port` | `33740` | Local UDP port |
| `--out` | `data/captures` | Parent directory for capture sessions |
| `--max-bytes` | `2048` | Maximum bytes read from each datagram |

Pass options through `ARGS` or run the module directly with `.venv/bin/python -m src.handlers.udp_capture --help`. See the [development guide](docs/development.md) for a loopback capture without a console and [AGENTS.md](AGENTS.md) for repository guidance.
