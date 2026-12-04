
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Chargement des donnees nettoyees
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/clean/boutiques_clean.csv")

print("Dimensions :", df.shape)

# Q1 - Diagnostic des boutiques recentes
recentes = df[df["anciennete_mois"] < 24].copy()
anciennes = df[df["anciennete_mois"] >= 24].copy()

print("\n===== Q1 : DIAGNOSTIC =====")
print("Nombre de boutiques recentes :", len(recentes))
print("Nombre de boutiques anciennes :", len(anciennes))

colonnes = [
    "boutique_id",
    "anciennete_mois",
    "ca_moyen_2024",
    "surface_m2",
    "loyer_mensuel_eur",
    "passage_pietons_jour",
    "concurrents_300m",
    "effectif",
    "amplitude_horaire_h"
]

print("\nCaracteristiques des boutiques recentes :")
print(recentes[colonnes].to_string(index=False))

# ==========================================
# Analyse statistique comparative
# ==========================================

indicateurs = [
    "ca_moyen_2024",
    "surface_m2",
    "loyer_mensuel_eur",
    "passage_pietons_jour",
    "concurrents_300m",
    "effectif",
    "amplitude_horaire_h"
]

comparaison = pd.DataFrame({
    "Recentes": recentes[indicateurs].mean(),
    "Anciennes": anciennes[indicateurs].mean()
})

# Calcul des ecarts en pourcentage
comparaison["Ecart_pct"] = (
    (comparaison["Recentes"] - comparaison["Anciennes"])
    / comparaison["Anciennes"] * 100
)

print("\n===== COMPARAISON DES MOYENNES =====")
print(comparaison.round(2))

# Calcul de la mediane du CA du reseau
mediane_ca = df["ca_moyen_2024"].median()

print("\nCA median du reseau :", round(mediane_ca, 2))

# Identification des boutiques recentes sous la mediane
recentes["Sous_mediane"] = (
    recentes["ca_moyen_2024"] < mediane_ca
)

print("\nPerformance des boutiques recentes :")
print(recentes[[
    "boutique_id",
    "ca_moyen_2024",
    "Sous_mediane"
]].to_string(index=False))

# ==========================================
# Q1 - Visualisation des resultats
# ==========================================

# Creation des dossiers de sortie
figures = ROOT / "outputs/figures"
tables = ROOT / "outputs/tables"

figures.mkdir(parents=True, exist_ok=True)
tables.mkdir(parents=True, exist_ok=True)

# Style des graphiques
plt.style.use("seaborn-v0_8-whitegrid")

# Graphique 1 : CA des boutiques recentes
plt.figure(figsize=(10, 6))

couleurs = [
    "#C65D57" if ca < mediane_ca else "#39856B"
    for ca in recentes["ca_moyen_2024"]
]

barres = plt.bar(
    recentes["boutique_id"],
    recentes["ca_moyen_2024"],
    color=couleurs,
    width=0.5
)

plt.axhline(
    mediane_ca,
    color="#34495E",
    linestyle="--",
    label=f"Mediane du reseau : {mediane_ca:.0f}"
)

plt.bar_label(barres, fmt="%.0f", padding=5)

plt.title("Q1 - Chiffre d'affaires des boutiques recentes")
plt.xlabel("Boutiques")
plt.ylabel("CA moyen 2024 (unite du fichier)")
plt.legend()
plt.ylim(0, recentes["ca_moyen_2024"].max() * 1.2)
plt.tight_layout()

plt.savefig(
    figures / "q1_ca_boutiques_recentes.png",
    dpi=300
)
plt.close()

# Graphique 2 : Ecarts entre les deux groupes
labels = [
    "Chiffre d'affaires",
    "Surface",
    "Loyer",
    "Passage pieton",
    "Concurrents",
    "Effectif",
    "Amplitude horaire"
]

ecarts = comparaison["Ecart_pct"]

plt.figure(figsize=(11, 6))

couleurs = [
    "#C65D57" if valeur < 0 else "#39856B"
    for valeur in ecarts
]

barres = plt.barh(labels, ecarts, color=couleurs)

plt.axvline(0, color="black", linewidth=1)
plt.bar_label(barres, fmt="%.1f%%", padding=5)
plt.xlim(min(-10, ecarts.min() - 12),
         max(10, ecarts.max() + 12))

plt.title("Q1 - Comparaison des boutiques recentes et anciennes")
plt.xlabel("Ecart relatif par rapport aux anciennes (%)")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig(
    figures / "q1_comparaison_groupes.png",
    dpi=300
)
plt.close()

# Export des resultats
comparaison.round(2).to_csv(
    tables / "q1_comparaison.csv"
)

recentes[colonnes + ["Sous_mediane"]].to_csv(
    tables / "q1_boutiques_recentes.csv",
    index=False
)

print("\nGraphiques et tableaux enregistres avec succes !")
