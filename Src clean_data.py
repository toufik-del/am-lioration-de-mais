from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "maize_ears.csv"
OUTPUT = ROOT / "results" / "maize_ears_clean.csv"

NUMERIC = [
    "ear_length_cm", "ear_diameter_cm", "kernel_rows", "kernels_per_row",
    "ear_weight_g", "cob_weight_g", "kernel_weight_g"
]

def main():
    df = pd.read_csv(INPUT)
    df.columns = df.columns.str.strip()
    df = df.dropna(how="all", subset=[c for c in df.columns if c != "ear_id"])
    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["variety"] = df["variety"].astype("string").str.strip()
    if df["ear_id"].duplicated().any():
        raise ValueError("Des identifiants ear_id sont dupliqués.")
    out = OUTPUT
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(f"{len(df)} lignes enregistrées dans {out}")
    print("Valeurs manquantes :\n", df.isna().sum())

if __name__ == "__main__":
    main()
