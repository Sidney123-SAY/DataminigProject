# Q5 et Q6 : ce local a-t-il le profil d'une boutique qui marche, et peut-on se fier à la réponse ?

**Auteur :** Joan-Steeve · **Branche :** `Joan-Steeve_Q5_Q6` · **Script :** `src/04_q5_q6_classification.py`

## 1. En bref

- **Question 5.** Le local proposé (95 m², 4 200 passages par jour, 2 concurrents à moins de 300 m) ressemble-t-il aux boutiques qui marchent déjà ?
- **Réponse.** Oui : il a environ **86 %** de chances de marcher. 6 de ses 7 boutiques les plus proches marchent.
- **Question 6.** Combien de fois la méthode se trompe-t-elle, et dans quel sens ?
- **Réponse.** Au seuil retenu (70 %), environ **2,4 erreurs sur 10**, presque toutes du côté « occasion ratée » (12) plutôt que « local mort validé » (2). Quand le modèle dit OUI, il a raison 9 fois sur 10.
- **Méthodes.** kNN (cours « Les k plus proches voisins ») pour la Q5 ; évaluation du kNN (cours « Évaluer un modèle ») pour la Q6.

## 2. Contexte et questions

Maison Delorme veut ouvrir 8 boutiques, chacune avec un bail de 9 ans. Un mauvais local coûte donc 9 ans de loyer pour une boutique qui ne rapporte pas assez.

| Question | Ce qu'on demande |
|---|---|
| Q5 | Avant même d'estimer un chiffre, on veut un premier tri : ce local a-t-il le profil d'une boutique qui marche ? |
| Q6 | Vous vous trompez combien de fois sur dix, et dans quel sens ? Mieux vaut rater une bonne occasion que signer neuf ans sur un local mort. |

La Q5 est une **classification** (réponse oui/non) : le cours adapté est le **kNN**. La Q6 mesure la fiabilité du kNN de la Q5 : le cours adapté est **Évaluer un modèle**.

## 3. Données utilisées

- **Fichier :** `data/clean/boutiques_clean.csv`, produit par le nettoyage de A. Il contient **59 boutiques** dont le chiffre d'affaires (CA) est connu. Les détails du nettoyage sont dans la partie de A.
- **Trois variables utilisées :** la surface (`surface_m2`), le passage piéton par jour (`passage_pietons_jour`) et le nombre de concurrents à moins de 300 m (`concurrents_300m`).

**Pourquoi ces trois variables ?** Ce sont les seules informations connues pour le local proposé. L'effectif, l'amplitude horaire, l'ancienneté et la part de vente à emporter n'existent pas pour un local qui n'est pas encore ouvert. Le loyer, le nombre d'habitants et le type d'emplacement ne sont pas donnés pour ce local.

**Ces variables ont-elles du sens ?** Oui : les boutiques qui marchent sont plus grandes (92 m² contre 67 m², valeur du milieu), plus passantes (4 858 contre 2 647 personnes par jour) et ont moins de concurrents (2,0 contre 2,9 en moyenne).

## 4. Définition de « boutique qui marche »

Le fichier n'a pas de colonne oui/non. Nous avons défini : **marche = CA mensuel supérieur ou égal à la médiane, soit 16 720 EUR.** Résultat : **30 boutiques marchent, 29 ne marchent pas.**

- **Pourquoi la médiane :** elle donne deux groupes équilibrés, n'impose pas de chiffre arbitraire et n'est pas tirée par les extrêmes (CA de 9 000 à 35 558 EUR).
- **Pourquoi pas un seuil fixe :** à 20 000 EUR, seules 14 boutiques sur 59 « marcheraient » (6 à 25 000 EUR), trop peu pour apprendre.

**Vérification de robustesse** (probabilité du local selon la définition) :

| Définition | CA mensuel minimum | Chances que le local marche |
|---|---|---|
| Souple (40e centile) | 15 276 EUR | 86 % |
| **Médiane (choix retenu)** | **16 720 EUR** | **86 %** |
| Exigeante (60e centile) | 17 736 EUR | 71 % |

La conclusion tient avec une définition normale, mais baisse à 71 % si l'on devient plus exigeant.

## 5. Méthode de la Q5 : le kNN

Principe : on cherche les **k boutiques existantes qui ressemblent le plus au local** (surface, passage, concurrents) et on regarde combien marchent. La proportion donne la probabilité ; si la majorité marche, la réponse est OUI.

- **Standardisation.** Le passage se compte en milliers, les concurrents en unités : sans précaution, le passage déciderait seul. Les variables sont donc standardisées.
- **Pipeline.** La standardisation et le kNN sont dans un même pipeline (`make_pipeline(StandardScaler(), KNeighborsClassifier(k))`) : la standardisation est refaite à chaque tour de validation, avec les seules boutiques d'apprentissage, pour éviter toute fuite de données.
- **Validation croisée.** 5 paquets, répétée 20 fois (100 tests), avec les mêmes proportions de boutiques qui marchent dans chaque paquet. Chaque boutique est prédite sans avoir été vue pendant l'apprentissage.
- **Référence.** Répondre OUI à tout le monde donne 51 % de bonnes réponses (30 boutiques sur 59). Un modèle utile doit faire mieux.

### Choix de k

| k | Exactitude | Précision | Rappel | F1 | AUC |
|---|---|---|---|---|---|
| 1 | 0,702 | 0,724 | 0,700 | 0,696 | 0,702 |
| 3 | 0,736 | 0,746 | 0,765 | 0,743 | 0,792 |
| 5 | 0,799 | 0,810 | 0,827 | 0,804 | 0,869 |
| **7** | **0,834** | **0,864** | 0,825 | **0,830** | 0,903 |
| 9 | 0,823 | 0,852 | 0,820 | 0,821 | 0,902 |
| 11 | 0,812 | 0,845 | 0,805 | 0,809 | 0,905 |
| 13 | 0,802 | 0,827 | 0,815 | 0,805 | 0,903 |
| 15 | 0,800 | 0,819 | 0,818 | 0,805 | 0,903 |
| 21 | 0,757 | 0,790 | 0,763 | 0,756 | 0,870 |

**Choix : k = 7**, qui obtient la meilleure exactitude, la meilleure précision et le meilleur F1. Avec k = 1 ou 3, le hasard pèse trop ; avec k = 21, les différences entre boutiques s'effacent. **À savoir :** l'incertitude est d'environ 0,11 (59 boutiques) : k = 7 et k = 9 sont presque équivalents.

![Choix de k](../outputs/figures/q5_choix_k.png)

## 6. Résultat de la Q5

Le local de 95 m², 4 200 passages par jour et 2 concurrents a **86 % de chances de marcher**. Ses 7 voisins les plus proches :

| Boutique | Surface | Passage par jour | Concurrents | CA mensuel | Marche ? |
|---|---|---|---|---|---|
| B150 | 100 m² | 4 705 | 2 | 20 286 EUR | oui |
| B109 | 90 m² | 3 687 | 2 | 19 561 EUR | oui |
| B139 | 92 m² | 5 764 | 2 | 20 610 EUR | oui |
| B161 | 82 m² | 3 468 | 2 | 14 322 EUR | non |
| B106 | 107 m² | 5 601 | 2 | 20 254 EUR | oui |
| B156 | 101 m² | 1 909 | 2 | 19 242 EUR | oui |
| B135 | 96 m² | 3 476 | 3 | 16 837 EUR | oui |

6 voisins sur 7 marchent, soit 6/7 ≈ 86 %.

## 7. Méthode de la Q6 : mesurer les erreurs

Un modèle peut se tromper de deux façons, qui n'ont pas la même gravité :

- **Faux positif** : le modèle dit OUI, mais le local est mauvais. C'est le cas le plus grave (9 ans de bail).
- **Faux négatif** : le modèle dit NON, mais le local aurait été bon. Une occasion ratée, acceptable : Delorme n'a besoin que de 8 ouvertures.

Les mesures utilisées : la **matrice de confusion**, la **précision** (quand le modèle dit OUI, a-t-il raison ?), le **rappel** (parmi les vraies bonnes boutiques, combien repère-t-il ?), le **F1** et l'**AUC** (qualité du classement, sans seuil). L'exactitude seule est insuffisante : elle met sur le même plan les deux types d'erreur.

### Choix du seuil de décision

Le seuil est la probabilité minimale pour dire OUI. Chaque boutique est prédite sans avoir été vue pendant l'apprentissage, puis on compte les erreurs :

| Seuil | Signalées OUI | Faux positifs | Faux négatifs | Erreurs sur 10 | Précision | Rappel | F1 |
|---|---|---|---|---|---|---|---|
| 40 % | 36 | 9 | 3 | 2,0 | 0,75 | 0,90 | 0,82 |
| 50 % | 29 | 4 | 5 | 1,5 | 0,86 | 0,83 | 0,85 |
| 60 % | 24 | 3 | 9 | 2,0 | 0,88 | 0,70 | 0,78 |
| **70 %** | **20** | **2** | **12** | **2,4** | **0,90** | **0,60** | **0,72** |
| 80 % | 13 | 1 | 18 | 3,2 | 0,92 | 0,40 | 0,56 |

**Choix : 70 %.** Règle : quand le modèle dit OUI, il doit avoir raison **au moins 9 fois sur 10** ; 70 % est le premier seuil qui atteint 90 % de précision.

| On passe de ... à ... | Faux positifs évités | Occasions ratées en plus |
|---|---|---|
| 40 % à 50 % | 5 | 2 |
| 50 % à 60 % | 1 | 4 |
| 60 % à 70 % | 1 | 3 |
| 70 % à 80 % | 1 | 6 |

Au-delà de 70 %, le prix d'un faux positif évité double. La direction n'a besoin que de 8 ouvertures et préfère rater une bonne occasion plutôt que signer un local mort : ce seuil prudent correspond à sa consigne.

**À savoir :** les seuils de 60 % et de 70 % ne diffèrent que d'un faux positif, ce qui reste dans la marge d'incertitude. Le cours précise aussi que le seuil se choisit idéalement en euros ; nous n'avons pas ces prix, notre justification est donc qualitative.

## 8. Résultat de la Q6

Au seuil de 70 % (59 boutiques) :

| | Le modèle dit NON | Le modèle dit OUI |
|---|---|---|
| **Le local est mauvais** | 27 (bien écartés) | **2** (faux positifs) |
| **Le local est bon** | **12** (faux négatifs) | 18 (bien repérés) |

- **Erreurs : 14 sur 59, soit environ 2,4 sur 10**, dont 12 occasions ratées et seulement 2 locaux morts validés.
- **Précision : 90 %** (18 OUI justes sur 20).
- **Rappel : 60 %** (18 des 30 boutiques qui marchent repérées).
- **AUC : 0,90** : le classement des boutiques est bon.
- Le local étudié (86 %) **passe tous les seuils testés**, y compris 80 %.

![Matrice de confusion](../outputs/figures/q6_confusion.png)

## 9. Alternatives écartées

| Alternative | Pourquoi pas |
|---|---|
| Régression linéaire | Elle prédit un nombre (le CA) et non un oui/non. Elle sert aux questions Q3 et Q4. |
| k-means, DBSCAN | Ils regroupent sans réponse connue. Ici le CA de chaque boutique est connu. |
| Arbre de décision | Testé à titre de comparaison (profondeur 3) : environ 67 % de bonnes réponses, contre 83 % pour le kNN. |
| Régression logistique | Non vue en cours : le sujet impose des méthodes vues en cours. |
| Seuil de 50 % | Il valide 4 locaux morts, contre 2 à 70 %. |
| Seuil de 80 % | Il ne repère que 12 des 30 bonnes boutiques (rappel de 40 %). |
| Tester sur les boutiques d'apprentissage | Le score serait trop beau. |
| Un seul découpage apprentissage/test | Avec 59 boutiques, le résultat dépendrait trop de la chance. |

## 10. Limites

- **59 boutiques seulement** : un cas pèse environ 2 %. Les chiffres sont des ordres de grandeur.
- **« Marche » est défini par nous** : avec une définition plus exigeante, la probabilité du local baisse à 71 %.
- **Trois variables seulement** : un local peut ressembler à des boutiques qui marchent tout en ayant un problème non mesuré (loyer, visibilité, type d'emplacement).
- **Un premier tri, pas une preuve** : le kNN dit que le local ressemble à des boutiques qui marchent, mais n'explique pas pourquoi elles marchent.

## 11. Conclusion et recommandation

Le local de 95 m² a environ **86 %** de chances de marcher : il passe le premier tri, y compris avec un seuil prudent de 70 %. Notre méthode se trompe environ 2,4 fois sur 10, presque toujours dans le sens acceptable (occasion ratée). Il reste à **confirmer ce premier tri par l'estimation du chiffre d'affaires de la Q3** (voir `outputs/tables/q3_estimation_ca.csv`) avant de signer un bail de 9 ans.

## 12. Fichiers produits et reproduction

| Fichier | Contenu |
|---|---|
| `src/04_q5_q6_classification.py` | Le script (Q5 et Q6) |
| `outputs/figures/q5_choix_k.png` | Courbe du choix de k |
| `outputs/figures/q6_confusion.png` | Matrice de confusion au seuil retenu |
| `outputs/tables/resultats_q5_q6.txt` | Tout ce que le script affiche |

**Pour relancer l'analyse** (bibliothèques : pandas, numpy, scikit-learn, matplotlib, voir `requirements.txt`) :

    python src/04_q5_q6_classification.py | tee outputs/tables/resultats_q5_q6.txt

**Réglages en haut du script :** `K_CHOISI = 7`, `SEUIL_CHOISI = 0.7`, `FICHIER = "data/clean/boutiques_clean.csv"`.