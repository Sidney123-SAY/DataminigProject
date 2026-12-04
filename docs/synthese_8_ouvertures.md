
# Synthèse stratégique : les 8 prochaines ouvertures de Maison Delorme

## 1. Objectif de la stratégie

Maison Delorme souhaite ouvrir huit nouvelles boutiques tout en limitant les risques commerciaux et financiers associés aux baux de neuf ans.

Les analyses réalisées dans les questions 1 à 9 permettent de proposer une stratégie fondée sur les données, en combinant le potentiel commercial des emplacements, les prévisions de chiffre d'affaires, la classification des boutiques, les formats existants et la répartition géographique du réseau.

Notre recommandation est de privilégier la qualité des emplacements plutôt que la rapidité des ouvertures.

## 2. Les enseignements des analyses

La Q1 montre que les boutiques récentes présentent en moyenne un chiffre d'affaires inférieur de 14,46 % à celui des boutiques anciennes. Leur passage piéton est également inférieur de 35,58 %. Le faible passage constitue donc une piste importante pour comprendre leurs difficultés, même si le faible nombre de boutiques récentes ne permet pas de généraliser ce constat.

La Q2 confirme l'importance du passage piéton. Celui-ci explique 67 % des variations du chiffre d'affaires dans la régression simple, contre seulement 18 % pour le loyer. Un loyer élevé ne garantit donc pas un bon potentiel commercial.

Les Q3 et Q4 permettent d'estimer le chiffre d'affaires d'un nouveau local et d'évaluer l'incertitude associée à cette estimation.

Les Q5 et Q6 permettent de sélectionner les locaux présentant un profil favorable tout en limitant les faux positifs.

Les Q7 et Q8 montrent que les petits formats à horaires longs présentent la meilleure productivité commerciale par mètre carré.

Enfin, la Q9 identifie deux zones au nord du réseau actuel qui constituent des pistes intéressantes pour les futures implantations.

## 3. Où ouvrir les nouvelles boutiques ?

L'analyse géographique met en évidence deux pôles existants, au sud-est et à l'ouest, ainsi que deux grandes zones moins couvertes au nord.

Nous recommandons de concentrer les premières recherches de locaux dans ces deux zones.

Toutefois, une zone vide ne garantit pas l'existence d'une demande suffisante. Avant de sélectionner un emplacement, Maison Delorme devra effectuer une étude de terrain comprenant :

- Le comptage du passage piéton à différents moments de la journée.
- L'analyse de la concurrence à proximité.
- L'identification des commerces, bureaux, logements et transports environnants.
- L'évaluation du risque de cannibalisation avec les boutiques existantes.
- La comparaison des loyers proposés.

L'analyse ne montre pas de cannibalisation nette dans le réseau actuel. Il reste néanmoins nécessaire d'évaluer ce risque pour chaque nouvelle implantation.


La première zone prioritaire se situe au nord-est, autour des coordonnées 48,880 et 2,388, et couvre environ 8 km², avec une distance maximale de 2,3 km à la boutique la plus proche.

La deuxième zone se situe au nord, au-dessus du pôle ouest, autour des coordonnées 48,892 et 2,312. Elle couvre également environ 8 km², avec une distance maximale de 2,7 km.

Le pôle sud-est, qui compte déjà 27 boutiques, ne constitue pas une priorité pour les nouvelles ouvertures. Nous recommandons également d'éviter les implantations immédiatement adjacentes aux boutiques Delorme situées en gare.

![Zones prioritaires](../outputs/figures/q9_carte_zones_vides.png)


## 4. Quel format de boutique privilégier ?

Les résultats du clustering distinguent trois formats de boutiques :

| Format | Surface représentative | CA par m² |
|---|---:|---:|
| Petit format à horaires longs | 69 m² | 229 |
| Format moyen à horaires courts | 77 m² | 208 |
| Grand format | 101 m² | 173 |

Le petit format présente la meilleure productivité commerciale par mètre carré.

Nous recommandons donc de privilégier des boutiques d'environ 60 à 80 m², avec un effectif initial proche de trois personnes et une amplitude horaire d'environ 13 à 14 heures, à adapter selon la fréquentation réelle.

Le grand format pourra être envisagé pour certains emplacements à fort potentiel, mais uniquement si le chiffre d'affaires prévisionnel justifie les coûts supplémentaires.

La productivité par mètre carré ne doit pas être confondue avec la rentabilité financière.

## 5. Critères de sélection des locaux

Pour chaque local candidat, nous recommandons d'utiliser les critères suivants :

| Critère | Recommandation |
|---|---|
| Passage piéton | Privilégier environ 4 800 passants par jour ou davantage |
| Surface | Privilégier 60 à 80 m² |
| Concurrence | Favoriser les emplacements avec une concurrence limitée |
| Loyer | Négocier en fonction du potentiel commercial |
| Effectif | Adapter les ressources humaines à la fréquentation |
| Localisation | Explorer en priorité les zones peu couvertes |
| Classification | Retenir un score favorable d'au moins 0,7 |

Ces critères constituent des repères de sélection et non des seuils universels. Ils doivent être adaptés aux caractéristiques de chaque emplacement.

## 6. Évaluation du local étudié

Le local proposé dans le sujet présente les caractéristiques suivantes :

- Surface : 95 m².
- Passage piéton : 4 200 personnes par jour.
- Concurrents à proximité : 2.

Le modèle de régression estime son chiffre d'affaires mensuel à environ 18 249 dans l'unité du fichier.

L'erreur absolue moyenne mesurée en validation croisée est de 2 249. En utilisant cette erreur comme marge indicative, on obtient une estimation comprise approximativement entre 16 000 et 20 500.

Cette fourchette ne constitue pas un intervalle de prédiction statistique garanti.

Le modèle de classification indique que six des sept boutiques les plus proches de ce profil dépassent le chiffre d'affaires médian, soit un score d'environ 86 %.

Ce score dépasse le seuil de décision de 0,7 retenu dans la Q6.

Notre décision est donc un GO conditionnel pour ce local. Son potentiel commercial est favorable, mais la signature du bail reste conditionnée à une étude financière intégrant le loyer, les salaires, les charges et les investissements nécessaires.

## 7. Processus de décision GO / NO GO

Chaque local devra suivre le même processus de sélection :

1. Étudier l'emplacement et mesurer le passage piéton.
2. Analyser la surface, la concurrence et le loyer.
3. Estimer le chiffre d'affaires avec le modèle de régression.
4. Évaluer le profil du local avec le modèle de classification.
5. Appliquer le seuil de décision de 0,7.
6. Vérifier la rentabilité prévisionnelle et les conditions du bail.
7. Prendre la décision finale d'ouverture.

Le seuil de 0,7 permet de limiter les faux positifs.

Sur les 59 boutiques étudiées, le modèle identifie 20 boutiques comme favorables, dont 18 correctement classées et 2 faux positifs. La précision est donc de 90 %.

En contrepartie, 12 boutiques favorables ne sont pas détectées.

Ce compromis est cohérent avec la stratégie de Maison Delorme : il est préférable de manquer certaines opportunités plutôt que de s'engager pendant neuf ans sur un emplacement présentant un risque commercial important.

## 8. Répartition des huit ouvertures

Nous recommandons un déploiement progressif en trois phases.

### Phase 1 : deux boutiques pilotes

Ouvrir une boutique pilote dans chacune des deux zones prioritaires identifiées au nord, sous réserve de trouver des locaux répondant aux critères de sélection.

Privilégier le petit format et suivre les performances commerciales réelles.

### Phase 2 : quatre nouvelles boutiques

Après validation des résultats des boutiques pilotes, ouvrir quatre boutiques supplémentaires.

La répartition géographique devra tenir compte des performances observées, de la demande locale et de la disponibilité des emplacements.

### Phase 3 : deux dernières boutiques

Sélectionner les deux derniers emplacements en fonction des résultats des six premières ouvertures.

Cette dernière phase permettra d'ajuster la stratégie et d'éviter de reproduire les éventuelles erreurs observées.

| Phase | Nombre de boutiques | Objectif |
|---|---:|---|
| Phase 1 | 2 | Tester les zones prioritaires |
| Phase 2 | 4 | Développer les implantations validées |
| Phase 3 | 2 | Optimiser et compléter le réseau |
| Total | 8 | Développement maîtrisé |

Cette répartition est une proposition stratégique et non un résultat directement produit par les modèles statistiques.

## 9. Suivi des performances

Après chaque ouverture, Maison Delorme devra suivre les indicateurs suivants :

- Chiffre d'affaires mensuel.
- Écart entre le chiffre d'affaires réel et prévisionnel.
- Nombre de tickets de caisse.
- Chiffre d'affaires par mètre carré.
- Fréquentation et évolution du passage.
- Poids du loyer dans le chiffre d'affaires.
- Coûts de personnel et marge d'exploitation.
- Impact éventuel sur les boutiques voisines.

Les résultats devront être utilisés pour améliorer les modèles et adapter les ouvertures suivantes.

## 10. Limites de notre étude

Notre stratégie repose sur plusieurs limites :

- Seulement 59 boutiques exploitables après nettoyage.
- Une seule année de ventes disponible.
- Seulement trois boutiques récentes identifiées dans les données nettoyées, contre 18 annoncées dans le sujet.
- Une incertitude sur l'unité réelle des montants financiers.
- L'absence du type d'emplacement dans le modèle de régression.
- L'absence de données financières complètes permettant de calculer la rentabilité réelle.
- L'utilisation du chiffre d'affaires médian comme indicateur de performance, et non comme seuil de rentabilité.
- L'absence de caractéristiques précises pour les huit futurs locaux.

Les modèles constituent donc des outils d'aide à la décision et ne remplacent pas une étude commerciale et financière complète.


- Une séparation relativement faible des clusters, avec un score de silhouette de 0,329.
- L'absence de données sur le passage piéton et la population dans les zones géographiques non couvertes.
- L'absence d'une démonstration causale concernant la cannibalisation entre les boutiques.
- L'absence d'une estimation du coût financier des faux positifs et des faux négatifs permettant de déterminer un seuil de classification économiquement optimal.


## 11. Conclusion générale

Maison Delorme doit privilégier une stratégie d'expansion progressive et sélective.

Les résultats mettent en évidence l'importance du passage piéton, l'intérêt des petits formats et la nécessité de contrôler les risques avant chaque ouverture.

Nous recommandons d'explorer les deux zones identifiées au nord, de sélectionner les locaux à l'aide des modèles de régression et de classification, puis de valider leur rentabilité avant tout engagement.

La stratégie de huit ouvertures réparties en trois phases permet de tester les hypothèses, de capitaliser sur les résultats réels et de réduire les risques associés aux baux de neuf ans.

L'objectif n'est pas simplement d'ouvrir huit boutiques, mais d'ouvrir huit boutiques présentant un potentiel commercial durable.
