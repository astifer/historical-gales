PYTHON ?= python3
.PHONY: build verify test pages
build:
	$(PYTHON) -m historical_gales build
pages: build
	$(PYTHON) scripts/pages.py
verify:
	$(PYTHON) -m historical_gales verify
test: verify
	$(PYTHON) -m unittest discover -s tests -v
