# GT7 Telemetry Parser

- Run the capture CLI as `python -m src.handlers.udp_capture` from the repository root. Keep CLI defaults in `src/utils/constants.py` and logging setup in `src/utils/logging.py`.
- Keep received datagrams byte-for-byte intact. Preserve the session directory and packet filenames when changing capture behavior.
- Use loopback, synthetic datagrams, and a temporary output directory for local verification. Keep real capture data and generated packet files out of Git.
- Run `make check` for CLI startup. For capture changes, also follow the loopback smoke check in [the development guide](docs/development.md).
- Update [README.md](README.md) and the Makefile help when the CLI or development commands change. Obtain explicit authorization before committing or pushing.
