.PHONY: venv install data graph plots test

venv:
	python -m venv .venv

install:
	. .venv/bin/activate && pip install -r requirements.txt

data:
	python -m src.data.load_data --input data/raw/POKEMON.xlsx --output data/processed/pokemon.parquet

graph:
	python -m src.graph.build_graph --input data/processed/pokemon.parquet --output reports/graph.gml

plots:
	python -m src.visualization.plots --graph reports/graph.gml --outdir reports/figures

test:
	pytest -q
