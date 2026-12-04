"""
Question 9 : sur la carte, les boutiques se concentrent-elles, se font-elles concurrence,
et y a-t-il des zones laissées vides ?

Lancer depuis la racine du projet : python src/q9_carte.py
Entrée : data/clean/boutiques_clean.csv (produit par src/01_nettoyage.py)
Sorties : outputs/tables/q9_*.csv et outputs/figures/q9_*.png
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # pas de fenêtre, on écrit directement les PNG
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.neighbors import NearestNeighbors

RACINE = Path(__file__).resolve().parent.parent
FIGURES = RACINE / "outputs" / "figures"
TABLES = RACINE / "outputs" / "tables"
FIGURES.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)

CA = "ca_moyen_2024"

# Mêmes couleurs par emplacement que dans la Q2.
COULEURS = {
    "gare": "#d62728",
    "centre commercial": "#1f77b4",
    "rue passante": "#2ca02c",
    "quartier résidentiel": "#ff7f0e",
}

b = pd.read_csv(RACINE / "data" / "clean" / "boutiques_clean.csv", encoding="utf-8")
print(f"{len(b)} boutiques")


# Étape 1 : passer des degrés aux kilomètres.
# DBSCAN et NearestNeighbors mesurent des distances : il faut une vraie unité, le km.
# Un degré de latitude fait toujours environ 111 km. Un degré de longitude est plus court
# quand on s'éloigne de l'équateur : on le multiplie par cos(latitude), environ 0,66 à Paris.
# On centre sur la position moyenne des boutiques pour que (0, 0) soit le milieu de la carte.
lat0 = b["latitude"].mean()
lon0 = b["longitude"].mean()
b["y_km"] = (b["latitude"] - lat0) * 111
b["x_km"] = (b["longitude"] - lon0) * 111 * np.cos(np.radians(lat0))
print(f"Centre : latitude {lat0:.5f}, longitude {lon0:.5f}")
print(f"Étendue : x de {b['x_km'].min():.2f} à {b['x_km'].max():.2f} km, "
      f"y de {b['y_km'].min():.2f} à {b['y_km'].max():.2f} km")

# Carte : couleur = emplacement, taille du point proportionnelle au CA, identifiant à côté.
fig, ax = plt.subplots(figsize=(10, 8))
for emplacement, couleur in COULEURS.items():
    groupe = b[b["emplacement"] == emplacement]
    ax.scatter(groupe["x_km"], groupe["y_km"], s=groupe[CA] / 60, c=couleur,
               alpha=0.7, edgecolors="black", label=f"{emplacement} ({len(groupe)})")
for _, ligne in b.iterrows():
    ax.annotate(ligne["boutique_id"], (ligne["x_km"], ligne["y_km"]),
                xytext=(5, 5), textcoords="offset points", fontsize=7)
ax.set_aspect("equal")  # 1 km fait la même longueur sur les deux axes
ax.set_xlabel("x (km, est-ouest)")
ax.set_ylabel("y (km, nord-sud)")
ax.set_title("Les 59 boutiques Delorme (taille du point = CA moyen 2024)")
ax.legend(title="Emplacement", markerscale=0.5)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIGURES / "q9_carte_boutiques.png", dpi=150)
plt.close(fig)


# Étape 2 : concurrence entre nos propres boutiques (cannibalisation).
# n_neighbors=2 car le 1er voisin d'une boutique est elle-même (distance 0) : le 2e est la plus proche.
XY = b[["x_km", "y_km"]]
voisins = NearestNeighbors(n_neighbors=2).fit(XY)
distances, indices = voisins.kneighbors(XY)
b["dist_voisine_km"] = distances[:, 1].round(3)
b["voisine"] = b["boutique_id"].values[indices[:, 1]]
print(f"\nDistance à la boutique Delorme la plus proche : médiane {b['dist_voisine_km'].median():.2f} km, "
      f"min {b['dist_voisine_km'].min():.2f} km, max {b['dist_voisine_km'].max():.2f} km")
b[["boutique_id", "emplacement", CA, "dist_voisine_km", "voisine"]].sort_values(
    "dist_voisine_km").to_csv(TABLES / "q9_voisine_plus_proche.csv", index=False, encoding="utf-8")

# Toutes les paires à moins de 500 m : radius_neighbors renvoie les voisins dans un rayon donné.
# On garde i < j pour ne pas compter deux fois la même paire (et pas la boutique avec elle-même).
dist_r, ind_r = voisins.radius_neighbors(XY, radius=0.5)
paires = []
for i in range(len(b)):
    for d, j in zip(dist_r[i], ind_r[i]):
        if i < j:
            paires.append({"boutique_1": b["boutique_id"][i], "emplacement_1": b["emplacement"][i],
                           "ca_1": round(b[CA][i]), "boutique_2": b["boutique_id"][j],
                           "emplacement_2": b["emplacement"][j], "ca_2": round(b[CA][j]),
                           "distance_m": round(d * 1000)})
paires = pd.DataFrame(paires).sort_values("distance_m")
print(f"\n{len(paires)} paires de boutiques à moins de 500 m :")
print(paires.to_string(index=False))
paires.to_csv(TABLES / "q9_paires_moins_500m.csv", index=False, encoding="utf-8")

# CA médian des boutiques qui ont une voisine Delorme proche contre les autres.
# On teste 3 seuils pour voir si la conclusion dépend du seuil, et on refait sans les gares
# car leur CA hors norme peut à lui seul faire bouger une médiane sur un petit groupe.
lignes = []
for nom, donnees in [("toutes", b), ("sans les gares", b[b["emplacement"] != "gare"])]:
    for seuil in [0.3, 0.5, 0.8]:
        proche = donnees["dist_voisine_km"] < seuil
        lignes.append({"boutiques": nom, "seuil_m": int(seuil * 1000),
                       "n_avec_voisine": proche.sum(),
                       "ca_median_avec_voisine": round(donnees.loc[proche, CA].median()),
                       "n_sans_voisine": (~proche).sum(),
                       "ca_median_sans_voisine": round(donnees.loc[~proche, CA].median())})
comparaison = pd.DataFrame(lignes)
comparaison["ecart"] = comparaison["ca_median_avec_voisine"] - comparaison["ca_median_sans_voisine"]
print("\n" + comparaison.to_string(index=False))
comparaison.to_csv(TABLES / "q9_cannibalisation.csv", index=False, encoding="utf-8")
# Conclusion : les écarts sont faibles devant la dispersion du CA et changent de signe selon le seuil
# (sans les gares, -926 à 300 m mais +1 078 à 500 m) : pas de signe net de cannibalisation.


# Étape 3 : concentrations avec DBSCAN.
# min_samples = 4 : deux fois le nombre de colonnes (x et y).
# Pas de standardisation : x et y sont déjà dans la même unité, le km.
# Courbe des distances au 4e voisin (la boutique compte comme son propre 1er voisin,
# comme dans DBSCAN où min_samples inclut le point lui-même).
MIN_SAMPLES = 4
d4, _ = NearestNeighbors(n_neighbors=MIN_SAMPLES).fit(XY).kneighbors(XY)
d4 = np.sort(d4[:, -1])
print("\nDistances au 4e voisin triées (km) :", np.round(d4, 2))

# La courbe monte doucement jusqu'à environ 1,0 km puis décolle (1,21, 1,46, 2,08...) :
# au-delà de 1 km on n'est plus dans un groupe mais sur une boutique isolée. On prend eps = 1 km.
EPS = 1.0
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(range(1, len(d4) + 1), d4, marker="o", markersize=3)
ax.axhline(EPS, color="red", linestyle="--", label=f"eps choisi = {EPS} km")
ax.set_xlabel("Boutiques triées")
ax.set_ylabel("Distance au 4e voisin (km)")
ax.set_title("Courbe des distances au 4e voisin (choix de eps)")
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIGURES / "q9_courbe_k_voisins.png", dpi=150)
plt.close(fig)

b["groupe"] = DBSCAN(eps=EPS, min_samples=MIN_SAMPLES).fit_predict(XY)
print(f"\nDBSCAN eps={EPS} : {b['groupe'].max() + 1} groupes, {(b['groupe'] == -1).sum()} boutiques en bruit (-1)")

# Stabilité : on relance avec des eps voisins et on regarde si les groupes changent beaucoup.
for eps in [0.8, 0.9, 1.0, 1.2]:
    labels = DBSCAN(eps=eps, min_samples=MIN_SAMPLES).fit_predict(XY)
    tailles = pd.Series(labels[labels >= 0]).value_counts().tolist()
    print(f"  eps={eps} : {labels.max() + 1} groupes de tailles {tailles}, bruit = {(labels == -1).sum()}")

# Portrait de chaque groupe et du bruit, avec des médianes (moins sensibles aux gares).
portrait = b.groupby("groupe").agg(
    n_boutiques=("boutique_id", "count"),
    ca_median=(CA, "median"),
    passage_median=("passage_pietons_jour", "median"),
    emplacement_frequent=("emplacement", lambda s: s.mode()[0]),
    x_centre_km=("x_km", "mean"),
    y_centre_km=("y_km", "mean"),
).round(1)
print("\n" + portrait.to_string())
portrait.to_csv(TABLES / "q9_groupes_dbscan.csv", encoding="utf-8")

# Le mode peut cacher une égalité : on affiche le décompte complet des emplacements par groupe.
print("\n" + pd.crosstab(b["groupe"], b["emplacement"]).to_string())
b[["boutique_id", "emplacement", CA, "x_km", "y_km", "groupe"]].to_csv(
    TABLES / "q9_boutiques_groupes.csv", index=False, encoding="utf-8")

fig, ax = plt.subplots(figsize=(10, 8))
for g in sorted(b["groupe"].unique()):
    groupe = b[b["groupe"] == g]
    if g == -1:
        ax.scatter(groupe["x_km"], groupe["y_km"], c="grey", s=60, label=f"bruit ({len(groupe)})")
    else:
        ax.scatter(groupe["x_km"], groupe["y_km"], s=60, edgecolors="black",
                   label=f"groupe {g} ({len(groupe)})")
for _, ligne in b.iterrows():
    ax.annotate(ligne["boutique_id"], (ligne["x_km"], ligne["y_km"]),
                xytext=(4, 4), textcoords="offset points", fontsize=7)
ax.set_aspect("equal")
ax.set_xlabel("x (km, est-ouest)")
ax.set_ylabel("y (km, nord-sud)")
ax.set_title(f"Concentrations trouvées par DBSCAN (eps = {EPS} km, min_samples = {MIN_SAMPLES})")
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIGURES / "q9_carte_dbscan.png", dpi=150)
plt.close(fig)


# Étape 4 : zones vides.
# Grille de points tous les 500 m sur le rectangle qui contient les boutiques.
xs = np.arange(b["x_km"].min(), b["x_km"].max(), 0.5)
ys = np.arange(b["y_km"].min(), b["y_km"].max(), 0.5)
gx, gy = np.meshgrid(xs, ys)
grille = pd.DataFrame({"x_km": gx.ravel(), "y_km": gy.ravel()})

# Distance de chaque point de la grille à la boutique la plus proche (1 voisin : les points
# de la grille ne sont pas des boutiques, donc pas besoin d'enlever le point lui-même).
dist_grille, _ = NearestNeighbors(n_neighbors=1).fit(XY).kneighbors(grille[["x_km", "y_km"]])
grille["dist_boutique_km"] = dist_grille[:, 0]
vides = grille[grille["dist_boutique_km"] > 1.5].copy()
print(f"\nGrille : {len(grille)} points, dont {len(vides)} à plus de 1,5 km de toute boutique")

# On regroupe les points vides qui se touchent (voisins sur la grille, diagonale = 0,71 km)
# avec DBSCAN, eps = 0,75 km et min_samples = 1 pour qu'aucun point vide ne soit mis de côté.
vides["zone"] = DBSCAN(eps=0.75, min_samples=1).fit_predict(vides[["x_km", "y_km"]])

# On repasse le centre de chaque zone en latitude / longitude (calcul inverse de l'étape 1)
# pour pouvoir le situer sur une vraie carte.
zones = vides.groupby("zone").agg(
    n_points=("x_km", "count"),
    x_centre_km=("x_km", "mean"),
    y_centre_km=("y_km", "mean"),
    dist_max_km=("dist_boutique_km", "max"),
)
zones["latitude"] = lat0 + zones["y_centre_km"] / 111
zones["longitude"] = lon0 + zones["x_centre_km"] / (111 * np.cos(np.radians(lat0)))
zones["surface_approx_km2"] = zones["n_points"] * 0.25  # chaque point couvre 0,5 x 0,5 km
zones = zones.sort_values("n_points", ascending=False).round(
    {"x_centre_km": 2, "y_centre_km": 2, "dist_max_km": 2, "latitude": 5, "longitude": 5})
print(zones.to_string())
zones.to_csv(TABLES / "q9_zones_vides.csv", encoding="utf-8")

# Limite : on ne connaît ni le passage ni la population dans ces zones, et une partie peut être
# un parc, la Seine ou une zone hors de notre ville. Ce sont des pistes à vérifier sur le terrain,
# pas des emplacements validés.
fig, ax = plt.subplots(figsize=(10, 8))
ax.scatter(vides["x_km"], vides["y_km"], c=vides["zone"], cmap="tab10", marker="s", s=120,
           alpha=0.35, label="point de grille à plus de 1,5 km")
for z, ligne in zones.iterrows():
    ax.annotate(f"zone {z}", (ligne["x_centre_km"], ligne["y_centre_km"]),
                fontsize=10, fontweight="bold", ha="center")
for emplacement, couleur in COULEURS.items():
    groupe = b[b["emplacement"] == emplacement]
    ax.scatter(groupe["x_km"], groupe["y_km"], c=couleur, s=40, edgecolors="black", label=emplacement)
ax.set_aspect("equal")
ax.set_xlabel("x (km, est-ouest)")
ax.set_ylabel("y (km, nord-sud)")
ax.set_title("Zones vides : plus de 1,5 km de toute boutique Delorme")
ax.legend(loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=8)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIGURES / "q9_carte_zones_vides.png", dpi=150, bbox_inches="tight")  # garde la légende
plt.close(fig)
