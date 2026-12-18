.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1770 demo
grafico:
	./bin/ara1770 grafico assets/grafico.svg
serve:
	./bin/ara1770 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1770 grafico /tmp/ara1770-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1770-grafico-check.svg
	./bin/ara1770 demo > /dev/null
	./bin/ara1770 splits exemplo/splits.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
