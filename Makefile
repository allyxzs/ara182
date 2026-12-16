.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara182 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara182 demo

grafico:
	./bin/ara182 grafico assets/grafico.svg

serve:
	./bin/ara182 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara182 grafico /tmp/ara182-grafico-check.svg
	diff assets/grafico.svg /tmp/ara182-grafico-check.svg
	./bin/ara182 demo > /dev/null
	./bin/ara182 analisar exemplo/circuito.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
