.PHONY: build validate check test review sources snapshot

build:
	python3 scripts/build.py

validate:
	python3 scripts/validate.py

check:
	python3 scripts/validate.py
	python3 scripts/build.py --check
	python3 -m unittest discover -s scripts/tests -p 'test_*.py'

test: check

review:
	python3 scripts/review_queue.py

sources:
	python3 scripts/check_sources.py

snapshot:
	python3 scripts/snapshot.py
