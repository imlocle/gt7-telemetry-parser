import argparse
import signal
import socket
import time
from datetime import datetime
from pathlib import Path

from src.utils.constants import (
    DEFAULT_UDP_HOST,
    DEFAULT_UDP_PORT,
    DEFAULT_PACKET_MAX_BYTES,
    CAPTURE_DIR,
)
from src.utils.logging import get_logger


logger = get_logger("gt7.udp")


class GracefulStop:
    """Handle Ctrl+C / SIGTERM cleanly."""

    stop = False

    @staticmethod
    def handler(signum, frame):  # noqa: ARG001
        GracefulStop.stop = True


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def session_dir(base: Path) -> Path:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    d = base / f"session_{ts}"
    ensure_dir(d)
    return d


def run(host: str, port: int, out_dir: Path, max_bytes: int) -> None:
    ensure_dir(out_dir)
    sess = session_dir(out_dir)

    logger.info("Starting UDP capture on %s:%s", host, port)
    logger.info("Writing raw packets to: %s", sess)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.settimeout(1.0)

    packet_count = 0
    last_log = time.time()

    while not GracefulStop.stop:
        try:
            data, addr = sock.recvfrom(max_bytes)
            packet_count += 1

            # Save as raw binary: packet_000001.bin, ...
            fname = sess / f"packet_{packet_count:06d}.bin"
            fname.write_bytes(data)

            # Log occasionally so console doesn't spam
            now = time.time()
            if now - last_log >= 2.0:
                logger.info(
                    "Packets captured: %d (latest %d bytes from %s)",
                    packet_count,
                    len(data),
                    addr,
                )
                last_log = now

        except socket.timeout:
            continue
        except OSError as e:
            logger.error("Socket error: %s", e)
            break

    logger.info("Stopping. Total packets captured: %d", packet_count)
    try:
        sock.close()
    except Exception:
        pass


def main():
    signal.signal(signal.SIGINT, GracefulStop.handler)
    signal.signal(signal.SIGTERM, GracefulStop.handler)

    parser = argparse.ArgumentParser(description="GT7 UDP packet capture (raw)")
    parser.add_argument("--host", default=DEFAULT_UDP_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_UDP_PORT)
    parser.add_argument("--out", default=str(CAPTURE_DIR))
    parser.add_argument("--max-bytes", type=int, default=DEFAULT_PACKET_MAX_BYTES)
    args = parser.parse_args()

    run(args.host, args.port, Path(args.out), args.max_bytes)


if __name__ == "__main__":
    main()
