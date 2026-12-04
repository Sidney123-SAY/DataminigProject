"""
Question 3 - Maison Delorme
Estimation du chiffre d'affaires moyen attendu pour un local :
                                                              - surface : 95 m²
                                                              - passage piétons : 4 200/jour
                                                              - concurrents à moins de 300 m : 2
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


# 1. Chargement de boutiques_clean.csv (59 boutiques)
racine_projet = Path(__file__).resolve().parent.parent
chemin_donnees = racine_projet / "data" / "clean" / "boutiques_clean.csv"
dossier_tables = racine_projet / "outputs" / "tables"
dossier_figures = racine_projet / "outputs" / "figures"

df = pd.read_csv(chemin_donnees, encoding="utf-8")

features_q3 = ["surface_m2", "passage_pietons_jour", "concurrents_300m"]
cible = "ca_moyen_2024"

X = df[features_q3]
y = df[cible]

# 2. Contrôle du domaine d'apprentissage 
print("=== Domaine observé sur boutiques_clean.csv (n =", len(df), ") ===")
for col in features_q3:
    print(
        f"{col:22s} | min={df[col].min():.1f} | "
        f"médiane={df[col].median():.1f} | max={df[col].max():.1f}"
    )

# 3. régression linéaire multiple
modele = LinearRegression()
modele.fit(X, y)

# 4. Estimation pour le local demandé
local_cible = pd.DataFrame(
    {
        "surface_m2": [95.0],
        "passage_pietons_jour": [4200.0],
        "concurrents_300m": [2.0],
    }
)

ca_estime = float(modele.predict(local_cible)[0])
r2_train = float(modele.score(X, y))

print("\n=== Régression linéaire multiple (Question 3) ===")
print(f"Ordonnée à l'origine (b) : {modele.intercept_:.2f}")
for col, coef in zip(features_q3, modele.coef_):
    print(f"Coefficient {col:22s} : {coef:+.4f}")
print(f"R² (apprentissage)        : {r2_train:.3f}")
print(f"CA estimé (unité fichier) : {ca_estime:.0f}")

# 5. Sauvegarde du tableau dans outputs/tables/ (convention du dépôt)
dossier_tables.mkdir(parents=True, exist_ok=True)
dossier_figures.mkdir(parents=True, exist_ok=True)

table_lisible = pd.DataFrame(
    [
        {
            "indicateur": "Surface du local (m²)",
            "valeur": 95.0,
            "lecture": f"Médiane réseau : {df['surface_m2'].median():.0f} m²",
        },
        {
            "indicateur": "Passage piétons / jour",
            "valeur": 4200.0,
            "lecture": f"Médiane réseau : {df['passage_pietons_jour'].median():.0f} / j",
        },
        {
            "indicateur": "Concurrents à moins de 300 m",
            "valeur": 2.0,
            "lecture": f"Médiane réseau : {df['concurrents_300m'].median():.0f}",
        },
        {
            "indicateur": "CA estimé (unité du fichier)",
            "valeur": round(ca_estime),
            "lecture": f"Médiane réseau : {y.median():.0f} ; R² apprentissage = {r2_train:.3f}",
        },
    ]
)
table_lisible.to_csv(dossier_tables / "q3_estimation_ca.csv", index=False, encoding="utf-8")
    

# 6. Graphique estimation_local
plt.figure(figsize=(8, 5))
plt.scatter(df["passage_pietons_jour"], df["ca_moyen_2024"], alpha=0.75, label="Boutiques existantes (n=59)")
plt.scatter([4200.0], [ca_estime], color="red", s=120, zorder=5, label=f"Local cible estimé ({ca_estime:.0f})")
plt.xlabel("Passage piétons par jour")
plt.ylabel("CA moyen 2024 (unité du fichier)")
plt.title("Question 3 - Positionnement du local cible (95 m², 4 200 passants/j, 2 concurrents)")
plt.legend()
plt.tight_layout()
plt.savefig(dossier_figures / "q3_estimation_local.png", dpi=150)
plt.close()