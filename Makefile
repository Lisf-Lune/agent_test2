.PHONY: setup test lint clean

setup:
	pip install -e .

test:
	pytest -q

lint:
	python -m compileall -q prodkit

clean:
	rm -rf build dist *.egg-info .pytest_cache report.md
