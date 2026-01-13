.PHONY: help install gui example test-mod-host clean

help:
	@echo "PiBoard - Commands:"
	@echo ""
	@echo "  make install        - Install dependencies with uv"
	@echo "  make gui            - Run GUI application"
	@echo "  make example        - Run example usage script"
	@echo "  make test-mod-host  - Test mod-host integration"
	@echo "  make clean          - Clean generated files"
	@echo ""

install:
	uv sync

gui:
	uv run piboard

example:
	uv run python example_usage.py

test-mod-host:
	uv run python mod_host_integration.py

clean:
	rm -rf *.json example_pedalboard.json
	rm -rf src/*.egg-info
	rm -rf build/ dist/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
