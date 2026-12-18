.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1498 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1498 demo
grafico:
	./bin/ara1498 grafico assets/grafico.svg
serve:
	./bin/ara1498 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1498 grafico /tmp/ara1498-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1498-grafico-check.svg
	./bin/ara1498 demo > /dev/null
	./bin/ara1498 assess exemplo/evidencias.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
