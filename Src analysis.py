from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import AgglomerativeClustering
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results" / "maize_ears_clean.csv"
FIG = ROOT / "figures"
RES = ROOT / "results"
TRAITS = ["ear_length_cm", "ear_diameter_cm", "kernel_rows",
          "kernels_per_row", "ear_weight_g", "cob_weight_g", "kernel_weight_g"]

def main():
    if not DATA.exists():
        raise FileNotFoundError("Exécutez d'abord python src/clean_data.py")
    FIG.mkdir(exist_ok=True)
    df = pd.read_csv(DATA)
    traits = [c for c in TRAITS if c in df.columns and df[c].notna().any()]
    if len(traits) < 2:
        raise ValueError("Renseignez au moins deux caractères quantitatifs avant l'analyse.")

    df[traits].describe().T.to_csv(RES / "descriptive_statistics.csv")
    df.groupby("variety", dropna=True)[traits].agg(["count", "mean", "std"]).to_csv(
        RES / "statistics_by_variety.csv"
    )

    corr = df[traits].corr()
    corr.to_csv(RES / "trait_correlations.csv")
    plt.figure(figsize=(9, 7))
    sns.heatmap(corr, annot=True, cmap="vlag", center=0)
    plt.title("Corrélations entre caractères des épis")
    plt.tight_layout()
    plt.savefig(FIG / "correlation_matrix.png", dpi=300)
    plt.close()

    # Boxplots by variety for quantitative traits
    for trait in traits:
        subset = df.dropna(subset=["variety", trait])
        if subset["variety"].nunique() >= 2:
            plt.figure(figsize=(max(8, subset["variety"].nunique()), 5))
            sns.boxplot(data=subset, x="variety", y=trait)
            plt.xticks(rotation=45, ha="right")
            plt.title(f"{trait} selon la variété")
            plt.tight_layout()
            plt.savefig(FIG / f"boxplot_{trait}.png", dpi=300)
            plt.close()

    # Exploratory PCA and hierarchical clustering
    X = df[traits].replace([np.inf, -np.inf], np.nan)
    valid = X.notna().any(axis=1)
    X = X.loc[valid]
    if len(X) >= 3:
        X = SimpleImputer(strategy="median").fit_transform(X)
        Z = StandardScaler().fit_transform(X)
        pca = PCA(n_components=2)
        scores = pca.fit_transform(Z)
        pca_df = pd.DataFrame(scores, columns=["PC1", "PC2"])
        pca_df["ear_id"] = df.loc[valid, "ear_id"].values
        pca_df["variety"] = df.loc[valid, "variety"].fillna("Non renseignée").astype(str).values
        pca_df.to_csv(RES / "pca_scores.csv", index=False)
        plt.figure(figsize=(8, 6))
        sns.scatterplot(data=pca_df, x="PC1", y="PC2", hue="variety")
        plt.title("ACP des caractères morpho-agronomiques")
        plt.tight_layout()
        plt.savefig(FIG / "pca_plot.png", dpi=300)
        plt.close()

        n_clusters = min(3, len(Z))
        labels = AgglomerativeClustering(n_clusters=n_clusters).fit_predict(Z) + 1
        pd.DataFrame({"ear_id": df.loc[valid, "ear_id"].values,
                      "variety": df.loc[valid, "variety"].values,
                      "cluster": labels}).to_csv(RES / "clusters.csv", index=False)

    # One-way ANOVA per trait: only exploratory; check design assumptions first.
    anova_rows = []
    for trait in traits:
        groups = [g[trait].dropna().values for _, g in df.groupby("variety")
                  if g[trait].notna().sum() >= 2]
        if len(groups) >= 2:
            f, p = stats.f_oneway(*groups)
            anova_rows.append({"trait": trait, "F_statistic": f, "p_value": p})
    if anova_rows:
        pd.DataFrame(anova_rows).to_csv(RES / "anova_by_trait.csv", index=False)

    print("Analyse terminée. Consulter les dossiers results/ et figures/.")

if __name__ == "__main__":
    main()
