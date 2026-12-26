# Makefile for python-recursive-descent-parser-vm
.PHONY: clean build test

all: build test

build:
	make -C src/

test:
	cd tests/ && python3 -m unittest discover

clean:
	rm -rf build/
