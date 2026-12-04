from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # pas de fenêtre, on écrit directement les PNG
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

RACINE = Path(__file__).resolve().parent.parent
FIGURES = RACINE / "outputs" / "figures"
TABLES = RACINE / "outputs" / "tables"
FIGURES.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)

CA = "ca_moyen_2024"

# Les colonnes qui décrivent le FORMAT d'une boutique : c'est ce que la question 8
# demande de reproduire à l'ouverture (surface, effectif, amplitude).
# On ne met PAS le CA dedans : on veut regrouper les boutiques selon leur format,
# puis regarder ensuite quel format vend le mieux. Si le CA servait à faire les
# groupes, on retrouverait forcément "CA bas / CA haut" et on n'apprendrait rien.
FORMAT = ["surface_m2", "effectif", "amplitude_horaire_h"]

b = pd.read_csv(RACINE / "data" / "clean" / "boutiques_clean.csv", encoding="utf-8")
print(f"{len(b)} boutiques, colonnes du format : {FORMAT}")


# Question 7 : combien de modèles de boutique ?

# 1) Standardiser : surface (35 à 130 m²), effectif (2 à 6) et amplitude (8 à 15 h)
# n'ont pas la même unité. Sans ça, la surface écraserait les autres dans la distance.
X = StandardScaler().fit_transform(b[FORMAT])

# 2) Lancer k-means pour k = 1 à 7 et noter l'inertie (méthode du coude)
#    et la silhouette (k = 1 impossible pour la silhouette).
# n_init=10 : on relance 10 fois et on garde le meilleur départ.
# random_state=42 : pour retrouver exactement le même résultat à chaque lancement.
resultats = []
for k in range(1, 8):
    modele = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    sil = silhouette_score(X, modele.labels_) if k > 1 else None
    resultats.append({"k": k, "inertie": round(modele.inertia_, 1),
                      "silhouette": None if sil is None else round(sil, 3)})
choix_k = pd.DataFrame(resultats)
print("\n" + choix_k.to_string(index=False))
choix_k.to_csv(TABLES / "q7_choix_k.csv", index=False, encoding="utf-8")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
ax1.plot(choix_k["k"], choix_k["inertie"], marker="o")
ax1.set_title("Méthode du coude")
ax1.set_xlabel("nombre de groupes k")
ax1.set_ylabel("inertie")
ax2.plot(choix_k["k"][1:], choix_k["silhouette"][1:], marker="o", color="#d62728")
ax2.set_title("Score de silhouette")
ax2.set_xlabel("nombre de groupes k")
ax2.set_ylabel("silhouette moyenne")
for ax in (ax1, ax2):
    ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIGURES / "q7_coude_silhouette.png", dpi=150)
plt.close(fig)

# 3) Choix de k = 3.
# - Coude : l'inertie baisse beaucoup de k = 2 à k = 3 (107 -> 77), puis beaucoup moins (77 -> 63).
# - Silhouette : k = 2 et k = 3 sont à égalité (0,33). Le cours dit que quand les
#   indicateurs hésitent, c'est le métier qui tranche : k = 3 donne un format de plus
#   à comparer, ce qui est plus utile pour décider des ouvertures.
K = 3
b["modele"] = KMeans(n_clusters=K, n_init=10, random_state=42).fit_predict(X)


# Question 8 : quel est le bon format pour chaque modèle ?

# Portrait de chaque groupe avec des médianes (pas tirées par les gares).
# On ajoute le CA, le CA par m² et le CA par euro de loyer : un grand format qui
# vend beaucoup n'est pas forcément rentable s'il coûte aussi beaucoup.
b["ca_par_m2"] = b[CA] / b["surface_m2"]
b["ca_par_euro_loyer"] = b[CA] / b["loyer_mensuel_eur"]
profils = b.groupby("modele").agg(
    n_boutiques=("boutique_id", "count"),
    surface_m2=("surface_m2", "median"),
    effectif=("effectif", "median"),
    amplitude_h=("amplitude_horaire_h", "median"),
    ca_median=(CA, "median"),
    ca_par_m2=("ca_par_m2", "median"),
    ca_par_euro_loyer=("ca_par_euro_loyer", "median"),
    passage_median=("passage_pietons_jour", "median"),
).round(2)
print("\nProfil des modèles :\n" + profils.to_string())
profils.to_csv(TABLES / "q8_profils_modeles.csv", encoding="utf-8")

# Où se trouvent ces modèles ? (un format peut être lié à un type d'emplacement)
print("\n" + pd.crosstab(b["modele"], b["emplacement"]).to_string())

# Lien avec l'idée de départ : CA bas / CA haut.
# On coupe à la médiane du CA : la moitié des boutiques de chaque côté.
b["niveau_ca"] = (b[CA] >= b[CA].median()).map({True: "CA haut", False: "CA bas"})
croise = pd.crosstab(b["modele"], b["niveau_ca"])
print("\nCombien de boutiques à CA bas / CA haut dans chaque modèle :\n" + croise.to_string())

# Ce qui distingue les boutiques à CA haut des boutiques à CA bas, format compris.
bas_haut = b.groupby("niveau_ca")[FORMAT + ["passage_pietons_jour", "loyer_mensuel_eur"]].median()
print("\nMédianes selon le niveau de CA :\n" + bas_haut.to_string())
bas_haut.to_csv(TABLES / "q8_ca_bas_haut.csv", encoding="utf-8")

# Graphique : surface, effectif, amplitude et CA par m² de chaque modèle.
fig, axes = plt.subplots(1, 4, figsize=(14, 4))
for ax, col, nom in zip(axes, ["surface_m2", "effectif", "amplitude_h", "ca_par_m2"],
                        ["Surface (m²)", "Effectif", "Amplitude (h/jour)", "CA par m²"]):
    ax.bar([f"modèle {m}" for m in profils.index], profils[col], color="#1f77b4")
    ax.set_title(nom)
    for i, v in enumerate(profils[col]):
        ax.text(i, v, f"{v:g}", ha="center", va="bottom", fontsize=9)
fig.suptitle("Profil médian de chaque modèle de boutique")
fig.tight_layout()
fig.savefig(FIGURES / "q8_profils_modeles.png", dpi=150)
plt.close(fig)

b[["boutique_id", "emplacement", "modele", "niveau_ca"] + FORMAT + [CA]].to_csv(
    TABLES / "q7_boutiques_modeles.csv", index=False, encoding="utf-8")