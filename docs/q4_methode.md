# Question 4 : quelle est l'erreur moyenne de prédiction et que disent les résidus ?

## Question

En Question 3, on a estimé un chiffre d'affaires moyen d'environ **18 249** (dans l'unité du fichier) pour un local candidat (`95 m²`, `4 200` passages piétons/jour, `2` concurrents dans un rayon de 300 m).

Avant de s'appuyer sur ce chiffre, il faut :
1. **Mesurer l'erreur moyenne de prédiction** sur des boutiques non vues pendant l'apprentissage (validation croisée) et vérifier qu'elle reste nettement sous la barre des **40 %**.
2. **Analyser les résidus** (`CA réel - CA prédit`) pour vérifier si les erreurs sont équilibrées autour de zéro ou si certains profils (comme les gares) s'écartent davantage.

L'étude porte sur les **59 boutiques nettoyées**, avec la cible `ca_moyen_2024` et les trois variables explicatives de la Question 3 (`surface_m2`, `passage_pietons_jour`, `concurrents_300m`).

## Ce qu'on a fait

L'analyse est organisée en deux parties dans `src/q4_evaluation.py` :

- **Partie 1 — Validation croisée en 5 tours (`KFold`, `shuffle=True`, `random_state=42`) :** à chaque tour, le modèle apprend sur 80 % des boutiques et prédit les 20 % restantes. On calcule la **MAE**, la **RMSE** et le **$R^2$** en **moyenne ± écart-type**, on compare au modèle « moyenne », et on rapporte la MAE au CA moyen du fichier pour la situer face au seuil de **40 %**.
  - Table : `/q4_kfold_metriques.csv`
  - Figure : `q4_kfold_erreur_par_pli.png`
  
- **Partie 2 — Analyse des résidus hors échantillon (`résidu = CA réel - CA prédit`) :** on examine le résidu moyen, la dispersion des résidus, les plus gros écarts individuels et le graphique des résidus selon le CA prédit.
  - Table : `q4_residus_synthese.csv`
  - Figure : `q4_residus_kfold.png`

## Ce qu'on a vérifié

- **Erreur de prédiction et seuil des 40 % :** la régression linéaire obtient une **MAE de `2 249 +/- 354`** (contre **`4 492`** pour le modèle « moyenne »), une **RMSE de `2 747 +/- 371`** et un **$R^2$ en validation de `0,702 +/- 0,169`**. L'erreur relative moyenne (`MAE / CA moyen`) est d'environ **13,1 %**, ce qui est **bien inférieur au seuil de 40 %**.

- **Résidus et profils de boutiques :** le résidu moyen global reste proche de zéro (`-9,1`), mais l'écart-type des résidus atteint **`2 806`**. Les plus gros écarts concernent notamment `B118` (gare sous-estimée d'environ `+7 934`) et `B127` (quartier résidentiel surestimé d'environ `-6 224`), avec une tendance globale à la sous-estimation sur les gares (où la fréquentation piétonne joue un rôle majeur).

- **Nuage des résidus (`q4_residus_kfold.png`) :** les écarts s'élargissent quelque peu lorsque le CA prédit augmente, ce qui montre que la relation linéaire résume bien la tendance générale mais reste moins précise sur les boutiques atypiques.

## Conclusion et recommandation

Avec une erreur relative d'environ **13,1 %** (bien sous les **40 %**), le modèle de régression linéaire fournit un repère utile pour évaluer le local candidat, à condition de **ne pas prendre `18 249` pour une valeur exacte**, mais pour une **fourchette prudente d'environ `16 000 à 20 500`** (`18 249 +/- 2 249`).

On peut **retenir le local candidat pour approfondir l'étude**, en vérifiant la solidité du projet sur le bas de la fourchette et en restant prudent si une future implantation se situe en **gare** (risque de sous-estimation).

Limites : l'échantillon compte 59 boutiques nettoyées et ce modèle à trois variables ne prend pas directement en compte le type d'emplacement (`gare`, `centre commercial`, `rue passante`, `quartier résidentiel`), ce qui explique une partie des écarts observés sur les cas atypiques.