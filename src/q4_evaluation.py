"""
Question 4 - Maison Delorme
Partie 1 : Évaluation de la régression linéaire multiple par validation croisée en 5 tours (K-Fold),
avec comparaison au modèle 'moyenne' (MAE, RMSE, R², moyenne ± écart-type).
Partie 2 : Analyse des résidus hors échantillon (CA réel - CA prédit).
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold

# 1. Chargement des 59 boutiques nettoyées et des 3 variables de la Question 3
racine_projet = Path(__file__).resolve().parent.parent
chemin_donnees = racine_projet / "data" / "clean" / "boutiques_clean.csv"
dossier_tables = racine_projet / "outputs" / "tables"
dossier_figures = racine_projet / "outputs" / "figures"
df = pd.read_csv(chemin_donnees)

features = ["surface_m2", "passage_pietons_jour", "concurrents_300m"]
cible = "ca_moyen_2024"

X = df[features]
y = df[cible]

# 2. Partie 1 : Validation croisée en 5 tours (K-Fold)
kf = KFold(n_splits=5, shuffle=True, random_state=42)

maes, rmses, r2s = [], [], []
base_maes, base_rmses = [], []
oof_preds = np.zeros(len(df))

for train_idx, val_idx in kf.split(X):
    X_train, y_train = X.iloc[train_idx], y.iloc[train_idx]
    X_val, y_val = X.iloc[val_idx], y.iloc[val_idx]

    modele = LinearRegression()
    modele.fit(X_train, y_train)
    preds = modele.predict(X_val)
    oof_preds[val_idx] = preds

    maes.append(float(mean_absolute_error(y_val, preds)))
    rmses.append(float(np.sqrt(mean_squared_error(y_val, preds))))
    r2s.append(float(r2_score(y_val, preds)))

    # Modèle de référence ('moyenne') : prédit la moyenne de l'apprentissage
    pred_base = np.full(len(y_val), y_train.mean())
    base_maes.append(float(mean_absolute_error(y_val, pred_base)))
    base_rmses.append(float(np.sqrt(mean_squared_error(y_val, pred_base))))

mae_moy, mae_std = float(np.mean(maes)), float(np.std(maes))
rmse_moy, rmse_std = float(np.mean(rmses)), float(np.std(rmses))
r2_moy, r2_std = float(np.mean(r2s)), float(np.std(r2s))

base_mae_moy = float(np.mean(base_maes))
base_rmse_moy = float(np.mean(base_rmses))

ca_moyen_global = float(y.mean())
erreur_rel_pct = (mae_moy / ca_moyen_global) * 100.0
statut_seuil = "Sous les 40 %" if erreur_rel_pct < 40.0 else "Au-dessus des 40 %"

print("=== PARTIE 1 : Validation croisée 5 tours (moyenne +/- écart-type) ===")
print(f"MAE  : {mae_moy:.0f} +/- {mae_std:.0f}  (modèle 'moyenne' : {base_mae_moy:.0f})")
print(f"RMSE : {rmse_moy:.0f} +/- {rmse_std:.0f}  (modèle 'moyenne' : {base_rmse_moy:.0f})")
print(f"R²   : {r2_moy:.3f} +/- {r2_std:.3f}")
print(f"Erreur relative (MAE / CA moyen) : {erreur_rel_pct:.1f} % -> {statut_seuil}")

# 3. Partie 2 : Analyse des résidus (résidu = réel - prédit)
residus = y - oof_preds
df_residus = df[["boutique_id", "emplacement", cible]].copy()
df_residus["ca_predit"] = np.round(oof_preds, 1)
df_residus["residu"] = np.round(residus, 1)
df_residus["erreur_abs"] = np.round(np.abs(residus), 1)

print("\n=== PARTIE 2 : Résidus hors échantillon (réel - prédit) ===")
print(f"Résidu moyen : {residus.mean():+.1f} | Écart-type : {residus.std():.0f} | Max |résidu| : {np.abs(residus).max():.0f}")
print("\nTop 3 des plus gros écarts absolus :")
print(df_residus.sort_values("erreur_abs", ascending=False).head(3).to_string(index=False))

print("\nRésidu moyen et |résidu| moyen par emplacement :")
print(
    df_residus.groupby("emplacement")[["residu", "erreur_abs"]]
    .mean()
    .round(1)
    .to_string()
)

# 4. Création des dossiers de sortie
dossier_tables.mkdir(parents=True, exist_ok=True)
dossier_figures.mkdir(parents=True, exist_ok=True)

# TABLE 1 (Partie 1) : Métriques K-Fold vs modèle 'moyenne'
table_kfold = pd.DataFrame(
    [
        {
            "indicateur": "MAE (unité du fichier)",
            "modele_lineaire": f"{mae_moy:.0f} +/- {mae_std:.0f}",
            "modele_moyenne": f"{base_mae_moy:.0f}",
            "gain_vs_moyenne": f"-{(1 - mae_moy / base_mae_moy) * 100:.0f} %",
            "lecture": "Erreur absolue moyenne (moyenne +/- écart-type sur 5 tours)",
        },
        {
            "indicateur": "RMSE (unité du fichier)",
            "modele_lineaire": f"{rmse_moy:.0f} +/- {rmse_std:.0f}",
            "modele_moyenne": f"{base_rmse_moy:.0f}",
            "gain_vs_moyenne": f"-{(1 - rmse_moy / base_rmse_moy) * 100:.0f} %",
            "lecture": "Fait peser davantage les grosses erreurs",
        },
        {
            "indicateur": "R² (validation)",
            "modele_lineaire": f"{r2_moy:.3f} +/- {r2_std:.3f}",
            "modele_moyenne": "0.000",
            "gain_vs_moyenne": f"+{r2_moy:.3f}",
            "lecture": "Part d'écart expliquée sur les plis de validation",
        },
        {
            "indicateur": "Erreur relative (MAE / CA moyen)",
            "modele_lineaire": f"{erreur_rel_pct:.1f} %",
            "modele_moyenne": "repère : 40.0 %",
            "gain_vs_moyenne": statut_seuil,
            "lecture": f"Calculé sur CA moyen = {ca_moyen_global:.0f} (n={len(df)})",
        },
    ]
)
table_kfold.to_csv(dossier_tables / "q4_kfold_metriques.csv", index=False)

# / FIGURE 1 (Partie 1) : MAE par tour de validation croisée /
tours = [f"Tour {i}" for i in range(1, 6)]
plt.figure(figsize=(8, 4.8))
plt.bar(tours, maes, color="#4C72B0", label="MAE du tour")
plt.axhline(base_mae_moy, color="#C44E52", linestyle="-.", linewidth=1.2, label=f"Modèle 'moyenne' ({base_mae_moy:.0f})")
plt.axhline(mae_moy, color="red", linestyle="--", linewidth=1.3, label=f"Moyenne K-Fold ({mae_moy:.0f} +/- {mae_std:.0f})")
plt.xlabel("Tour de validation croisée (5-Fold)")
plt.ylabel("MAE (unité du fichier)")
plt.title("Question 4 - Erreur MAE par tour en validation croisée (5 plis)")
plt.legend()
plt.tight_layout()
plt.savefig(dossier_figures / "q4_kfold_erreur_par_pli.png", dpi=150)
plt.close()

# / TABLE 2 (Partie 2) : Synthèse des résidus /
top3 = df_residus.sort_values("erreur_abs", ascending=False).head(3).reset_index(drop=True)

lignes_residus = [
    {
        "indicateur": "Résidu moyen (réel - prédit)",
        "valeur": f"{residus.mean():+.1f}",
        "lecture": "Proche de 0 : pas de biais global systématique",
    },
    {
        "indicateur": "Écart-type des résidus",
        "valeur": f"{residus.std():.0f}",
        "lecture": "Dispersion globale des erreurs hors échantillon",
    },
    {
        "indicateur": "Plage des résidus (min / max)",
        "valeur": f"{residus.min():.0f} / {residus.max():+.0f}",
        "lecture": f"Plus grand écart absolu : {np.abs(residus).max():.0f}",
    },
]

for rang, row in top3.iterrows():
    sens = "sous-estimé" if row["residu"] > 0 else "surestimé"
    lignes_residus.append(
        {
            "indicateur": f"Plus gros écart #{rang + 1} ({row['boutique_id']})",
            "valeur": f"{row['residu']:+.0f}",
            "lecture": f"{row['emplacement']} — réel {row[cible]:.0f} vs prédit {row['ca_predit']:.0f} ({sens})",
        }
    )

table_residus = pd.DataFrame(lignes_residus)
table_residus.to_csv(dossier_tables / "q4_residus_synthese.csv", index=False)

# FIGURE 2 (Partie 2) : Résidus en fonction du CA prédit 
plt.figure(figsize=(8, 5))
plt.scatter(oof_preds, residus, alpha=0.8, label="Boutiques (n=59, hors pli)")
plt.axhline(0, color="red", linestyle="--", linewidth=1.2, label="Résidu nul (0)")
plt.axhline(mae_moy, color="gray", linestyle=":", linewidth=1.1, label=f"+/- MAE ({mae_moy:.0f})")
plt.axhline(-mae_moy, color="gray", linestyle=":", linewidth=1.1)
plt.xlabel("CA prédit en validation croisée (unité du fichier)")
plt.ylabel("Résidu = CA réel - CA prédit (unité du fichier)")
plt.title("Question 4 - Résidus en fonction de la prédiction (validation 5-Fold)")
plt.legend()
plt.tight_layout()
plt.savefig(dossier_figures / "q4_residus_kfold.png", dpi=150)
plt.close()

print("\n2 tables et 2 figures Q4 générées dans outputs/tables/ et outputs/figures/.")