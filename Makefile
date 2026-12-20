.PHONY: test demo clean

test:
	python3 -m unittest discover -s tests -t . -v

demo:
	python3 demo.py

clean:
	find . -name '__pycache__' -type d -prune -exec rm -rf {} +
