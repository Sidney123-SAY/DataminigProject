# Question 3 : quel chiffre d'affaires moyen peut-on estimer pour le local proposé ?

## La question

Après le nettoyage des données et l'analyse exploratoire, l'objectif de la Question 3 est d'estimer le **chiffre d'affaires moyen (`ca_moyen_2024`)** d'un local candidat à partir de ses caractéristiques :

- **Surface :** `95 m²` (`surface_m2`)
- **Fréquentation piétonne :** `4 200` passages par jour (`passage_pietons_jour`)
- **Concurrence à proximité :** `2` concurrents dans un rayon de 300 m (`concurrents_300m`)

L'analyse s'appuie sur les **59 boutiques nettoyées** (`data/clean/boutiques_clean.csv`), et les montants sont exprimés dans l'unité du fichier.

## Ce qu'on a fait

On a ajusté un modèle de **régression linéaire multiple** (`LinearRegression`) sur les 59 boutiques nettoyées :

- **Variable cible :** `ca_moyen_2024`
- **Variables explicatives :** `surface_m2`, `passage_pietons_jour` et `concurrents_300m`

Le script `src/q3_estimation.py` vérifie d'abord la plage des valeurs observées sur les boutiques existantes, entraîne le modèle, calcule l'estimation ponctuelle du local (**~18 249** dans l'unité du fichier) et génère :

- **Table :** `outputs/tables/q3_estimation_ca.csv`
- **Figure :** `outputs/figures/q3_estimation_local.png`

## Ce qu'on a vérifié

- **Ajustement sur les données d'apprentissage :** le modèle obtient un $R^2$ d'apprentissage d'environ **0,831**, indiquant qu'une part notable des écarts de CA entre boutiques est associée à la surface, au passage piéton et à la concurrence à moins de 300 m.
- **Domaine observé et positionnement (`q3_estimation_local.png`) :** les caractéristiques du local (`95 m²`, `4 200` passages/jour, `2` concurrents < 300 m) restent dans la plage des valeurs observées sur les boutiques nettoyées, sans extrapolation extrême hors du périmètre des données.
- **Lecture des coefficients :** chaque coefficient s'interprète en présence des autres variables du modèle et reste valable sur les boutiques observées.

## Conclusion et recommandation

L'estimation ponctuelle d'environ **18 249** (dans l'unité du fichier) montre que le local candidat a un **potentiel commercial intéressant**. Comme il s'agit d'une estimation ponctuelle issue d'un modèle linéaire, il conviendra de la croiser avec l'erreur mesurée en **Question 4** (soit une fourchette prudente d'environ **16 000 à 20 500**) ainsi qu'avec le loyer et les conditions d'exploitation du local.

Limites : l'échantillon comprend 59 boutiques nettoyées et trois variables quantitatives ; le modèle n'intègre pas directement le type d'emplacement (`gare`, `centre commercial`, `rue passante`, `quartier résidentiel`), qui joue un rôle important dans les écarts observés en Question 4.