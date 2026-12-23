PYTHON ?= python3
.PHONY: build verify test
build:
	$(PYTHON) -m historical_gales build
verify:
	$(PYTHON) -m historical_gales verify
test: verify
	$(PYTHON) -m unittest discover -s tests -v
