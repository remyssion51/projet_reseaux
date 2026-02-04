# Pokemon — Réseau d’associations & construction d’équipes

Projet data qui modélise les liens entre Pokémon (taux d’association en équipe) sous forme de **graphe** afin d’explorer :
- quels Pokémon sont le plus “connectés”
- quelles **synergies** apparaissent (communautés / clusters)
- des pistes pour la **construction d’équipes**

> Le notebook d’origine est dans `notebooks/pokemon.ipynb`.  
> La logique est progressivement extraite dans `src/` pour rendre le projet reproductible.

## Données

Le notebook charge un fichier Excel :

- `data/raw/POKEMON.xlsx`

Ce fichier n’est **pas** versionné (souvent trop lourd / pas redistribuable).  
Place-le dans `data/raw/` avec ce nom.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
```

## Lancer le pipeline (version script)

1) Préparer / vérifier les données :

```bash
python -m src.data.load_data --input data/raw/POKEMON.xlsx --output data/processed/pokemon.parquet
```

2) Construire le graphe et exporter les métriques :

```bash
python -m src.graph.build_graph --input data/processed/pokemon.parquet --output reports/graph.gml
```

3) Générer quelques figures :

```bash
python -m src.visualization.plots --graph reports/graph.gml --outdir reports/figures
```

## Structure du repo

```
notebooks/                 # exploration
src/
  data/                    # chargement / préparation
  graph/                   # construction du graphe + métriques
  visualization/           # figures
data/
  raw/                     # données brutes (non versionnées)
  processed/               # données transformées (non versionnées)
reports/
  figures/                 # images exportées
tests/                     # tests (à compléter)
```
