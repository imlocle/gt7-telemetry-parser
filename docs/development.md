# Development

The [capture entry point](../src/handlers/udp_capture.py) owns argument parsing, signal handling, and the UDP receive loop. [Constants](../src/utils/constants.py) define the default socket settings and output directory. [Logging](../src/utils/logging.py) configures console output.

## Local verification

Run `make check` to verify imports and argument parsing. To exercise a capture, start the listener on an unused loopback port and write to a temporary directory.

```sh
capture_dir=$(mktemp -d)
make run ARGS="--host 127.0.0.1 --port 33741 --out $capture_dir"
```

After the listener starts, send one synthetic datagram from another terminal.

```sh
.venv/bin/python -c 'import socket; s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.sendto(b"gt7-smoke", ("127.0.0.1", 33741)); s.close()'
```

Stop the listener with Ctrl+C. Read the first packet in the capture directory with `cat "$capture_dir"/session_*/packet_000001.bin`. It should contain `gt7-smoke`. For repeated captures, use a fresh output directory to avoid reusing a session directory created in the same second.
