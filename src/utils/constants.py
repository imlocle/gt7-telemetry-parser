from pathlib import Path

DEFAULT_UDP_HOST = "0.0.0.0"
DEFAULT_UDP_PORT = 33740  # common GT7 telemetry port
DEFAULT_PACKET_MAX_BYTES = 2048

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
CAPTURE_DIR = DATA_DIR / "captures"
