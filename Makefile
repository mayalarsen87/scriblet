.PHONY: dev test install clean

install:
	pip install -r requirements-dev.txt

dev:
	flask --app scriblet run --debug

test:
	pytest -q

clean:
	rm -rf __pycache__ .pytest_cache instance/*.sqlite
