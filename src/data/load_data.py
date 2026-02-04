from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def load_pokemon_xlsx(path: Path) -> pd.DataFrame:
    """Charge le fichier Excel et met 'Nom' en index si présent."""
    df = pd.read_excel(path)
    if "Nom" in df.columns:
        df = df.set_index("Nom")
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Charge POKEMON.xlsx et exporte un fichier parquet.")
    parser.add_argument("--input", type=Path, required=True, help="Chemin vers data/raw/POKEMON.xlsx")
    parser.add_argument("--output", type=Path, required=True, help="Chemin de sortie (ex: data/processed/pokemon.parquet)")
    args = parser.parse_args()

    df = load_pokemon_xlsx(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.output)
    print(f"✅ Export OK: {args.output} ({df.shape[0]} lignes, {df.shape[1]} colonnes)")


if __name__ == "__main__":
    main()
