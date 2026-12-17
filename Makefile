PYTHON ?= python3

.PHONY: test run

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -v

run:
	$(PYTHON) src/asm.py tests/spec_program.csv out.bin --test
