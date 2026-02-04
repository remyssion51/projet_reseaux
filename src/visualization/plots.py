from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


def plot_degree_hist(G: nx.Graph, outpath: Path) -> None:
    degrees = [d for _, d in G.degree()]
    plt.figure()
    plt.hist(degrees, bins=30)
    plt.title("Distribution des degrés")
    plt.xlabel("Degré")
    plt.ylabel("Nombre de Pokémon")
    outpath.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def plot_top_degree(G: nx.Graph, outpath: Path, top_n: int = 20) -> None:
    deg = sorted(G.degree(), key=lambda x: x[1], reverse=True)[:top_n]
    names = [x[0] for x in deg][::-1]
    vals = [x[1] for x in deg][::-1]

    plt.figure(figsize=(8, 6))
    plt.barh(names, vals)
    plt.title(f"Top {top_n} Pokémon les plus connectés (degré)")
    plt.xlabel("Degré")
    outpath.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(outpath, dpi=200)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère quelques figures à partir d'un graphe .gml")
    parser.add_argument("--graph", type=Path, required=True, help="Chemin vers reports/graph.gml")
    parser.add_argument("--outdir", type=Path, required=True, help="Dossier de sortie (ex: reports/figures)")
    args = parser.parse_args()

    G = nx.read_gml(args.graph)

    plot_degree_hist(G, args.outdir / "degree_hist.png")
    plot_top_degree(G, args.outdir / "top_degree.png")
    print(f"✅ Figures générées dans {args.outdir}")


if __name__ == "__main__":
    main()
