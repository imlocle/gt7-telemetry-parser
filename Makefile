.PHONY: help install run check

PYTHON ?= .venv/bin/python
ARGS ?=

help:
	@echo "GT7 Telemetry Parser | Local Development"
	@echo "  make install   Install requirements into the virtual environment"
	@echo "  make run       Start raw UDP capture (pass options with ARGS)"
	@echo "  make check     Load the capture CLI and verify its help command"

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) -m src.handlers.udp_capture $(ARGS)

check:
	$(PYTHON) -m src.handlers.udp_capture --help
