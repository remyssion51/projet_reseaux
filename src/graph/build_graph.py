from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

import networkx as nx
import pandas as pd


def infer_teammate_columns(df: pd.DataFrame) -> list[str]:
    """Déduit les colonnes coéquipiers (ex: tm1, tm2, tm3...)"""
    cols = [c for c in df.columns if str(c).lower().startswith("tm")]
    # tri naturel tm1, tm2, ...
    def key(c: str) -> int:
        s = "".join(ch for ch in str(c) if ch.isdigit())
        return int(s) if s else 0
    return sorted(cols, key=key)


def build_association_graph(df: pd.DataFrame, teammate_cols: Iterable[str] | None = None) -> nx.Graph:
    """Construit un graphe non orienté Pokémon–Pokémon à partir des colonnes tm*.

    Ajoute un poids 'weight' = nombre d'apparitions de la relation.
    """
    if teammate_cols is None:
        teammate_cols = infer_teammate_columns(df)

    G = nx.Graph()

    # noeuds = index (Nom) si disponible, sinon colonne 0
    if df.index.name is not None:
        pokemon_names = df.index.astype(str)
    else:
        pokemon_names = df.iloc[:, 0].astype(str)

    for name in pokemon_names:
        G.add_node(name)

    for pkmn, row in zip(pokemon_names, df.itertuples(index=False), strict=False):
        # accès par df.loc pour garder simple
        row_series = df.loc[pkmn] if pkmn in df.index else None

        if row_series is None:
            continue

        for col in teammate_cols:
            teammate = row_series.get(col, None)
            if pd.isna(teammate) or teammate is None:
                continue
            teammate = str(teammate)

            if teammate not in G:
                G.add_node(teammate)

            if G.has_edge(pkmn, teammate):
                G[pkmn][teammate]["weight"] += 1
            else:
                G.add_edge(pkmn, teammate, weight=1)

    return G


def main() -> None:
    parser = argparse.ArgumentParser(description="Construit un graphe d'associations entre Pokémon.")
    parser.add_argument("--input", type=Path, required=True, help="Parquet produit par load_data.py")
    parser.add_argument("--output", type=Path, required=True, help="Fichier graphe (ex: reports/graph.gml)")
    args = parser.parse_args()

    df = pd.read_parquet(args.input)
    G = build_association_graph(df)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    # GML est pratique pour Gephi / NetworkX
    nx.write_gml(G, args.output)
    print(f"✅ Graphe exporté: {args.output} (nodes={G.number_of_nodes()}, edges={G.number_of_edges()})")


if __name__ == "__main__":
    main()
