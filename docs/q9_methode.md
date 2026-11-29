# Question 9 : ce que montre la carte des boutiques

## La question

En regardant la carte, on veut savoir trois choses : est-ce que les boutiques se concentrent quelque part, est-ce que certaines se font concurrence entre elles, et est-ce qu'il reste des zones sans boutique Delorme.

On travaille sur les 59 boutiques gardées après le nettoyage, avec le CA moyen de 2024. Tout est dans le script `src/q9_carte.py`.

## Ce qu'on a fait

D'abord, on a transformé la longitude et la latitude en coordonnées x et y en kilomètres, avec comme origine le centre des boutiques (latitude 48,85068, longitude 2,33745).
Un degré de latitude fait environ 111 km. Un degré de longitude est plus court à Paris, donc on le multiplie par cos(latitude), environ 0,66.
Il fallait le faire parce que les méthodes qui suivent mesurent des distances, et une distance en degrés ne veut rien dire. Les boutiques tiennent dans un rectangle d'environ 10 km sur 8 km (carte `q9_carte_boutiques.png`).

Pour la concurrence entre nos boutiques, on a cherché avec NearestNeighbors la boutique Delorme la plus proche de chacune.
La distance médiane est de 340 m, la plus petite de 69 m (B138 et B161) et la plus grande de 3,8 km.
On a trouvé 50 paires de boutiques à moins de 500 m l'une de l'autre (`q9_paires_moins_500m.csv`).
Ensuite, on a comparé le CA médian des boutiques qui ont une autre boutique Delorme proche avec celui des autres :

| Boutiques | Seuil | Avec une voisine proche | Sans voisine proche | Écart |
|---|---|---|---|---|
| Toutes | 300 m | 16 961 € (26) | 16 294 € (33) | +667 € |
| Toutes | 500 m | 16 977 € (42) | 15 658 € (17) | +1 319 € |
| Toutes | 800 m | 16 635 € (46) | 13 948 € (13) | +2 687 € |
| Sans les gares | 300 m | 15 224 € (22) | 16 150 € (32) | -926 € |
| Sans les gares | 500 m | 16 376 € (38) | 15 298 € (16) | +1 078 € |
| Sans les gares | 800 m | 16 150 € (42) | 13 521 € (12) | +2 629 € |

Le nombre de boutiques de chaque groupe est entre parenthèses.

Pour les concentrations, on a utilisé DBSCAN sur x et y, sans standardiser puisque les deux colonnes sont déjà en km.
On a pris min_samples = 4, deux fois le nombre de colonnes.
Pour eps, on a tracé la distance de chaque boutique à son 4e voisin, triée (`q9_courbe_k_voisins.png`). La courbe monte doucement jusqu'à environ 1 km puis décolle d'un coup (1,21 km, 1,46 km, puis jusqu'à 4,5 km). On a donc choisi eps = 1 km.

Pour les zones vides, on a posé une grille de points espacés de 500 m sur le rectangle des boutiques (340 points). Pour chaque point, on a calculé la distance à la boutique la plus proche avec NearestNeighbors.
Un point à plus de 1,5 km de toute boutique compte comme vide. On a ensuite regroupé les points vides qui se touchent pour en faire des zones.

## Ce qu'on a vérifié

- Le seuil de 500 m est arbitraire, donc on a refait la comparaison à 300 m et à 800 m.
- Les 5 gares ont un CA très au-dessus des autres et pouvaient fausser les médianes, donc on a tout refait sans elles.
- Pour DBSCAN, on a relancé avec eps = 0,8, 0,9 et 1,2 km. On retrouve toujours les deux mêmes groupes principaux (un de 27 boutiques au sud-est, un de 14 à 24 boutiques à l'ouest). À 0,9 km, le groupe de l'ouest se coupe en deux, et seul le nombre de points de bruit change vraiment (de 6 à 18).
- Les deux paires les plus proches sont une boutique de rue collée à une gare (B161 à 69 m de B138, B149 à 102 m de B136). B149 a un CA faible (9 767 €), mais elle a aussi très peu de passage (2 290 piétons par jour). Son CA s'explique donc par son passage, pas par la gare d'à côté.

## Les résultats

Concentrations : oui, les boutiques se concentrent en deux endroits (`q9_carte_dbscan.png`).
- Au sud-est, 27 boutiques, surtout des rues passantes et des quartiers résidentiels, avec 2 gares. Le CA médian est de 16 812 € et la voisine la plus proche est en médiane à 250 m.
- À l'ouest, 21 boutiques, surtout des rues passantes. Le CA médian est de 16 007 € et la voisine la plus proche est en médiane à 340 m.
- 11 boutiques isolées sont classées en bruit. Leur CA médian est plus bas (13 948 €), comme leur passage (3 138 contre environ 3 600 dans les groupes). Il y a autant de rues passantes que de quartiers résidentiels (4 chacun).

Concurrence entre nos boutiques : on ne voit pas de signe de cannibalisation.
Les boutiques qui ont une voisine Delorme proche ne vendent pas moins que les autres, elles vendent même plutôt plus à 500 m et 800 m. À 300 m sans les gares, l'écart s'inverse (-926 €), mais il reste petit à côté des écarts de CA entre boutiques, et il change de signe selon le seuil.
L'explication la plus probable est que les boutiques proches les unes des autres sont dans des quartiers passants, et que ça compense largement le partage des clients.

Zones vides : il y a deux grandes zones sans boutique, toutes les deux au nord (`q9_carte_zones_vides.png`, `q9_zones_vides.csv`).
- Zone au nord-est, centrée vers latitude 48,880 et longitude 2,388, sur environ 8 km². Le point le plus éloigné est à 2,3 km d'une boutique.
- Zone au nord, au-dessus du groupe de l'ouest, centrée vers latitude 48,892 et longitude 2,312, sur environ 8 km². Le point le plus éloigné est à 2,7 km d'une boutique.
- Deux petites zones au sud-ouest et au sud-est (0,5 à 1,25 km²) sont surtout des coins du rectangle, au bord de la zone étudiée. On ne les compte pas comme de vraies pistes.

## Limites

On ne connaît ni le passage piéton ni la population dans les zones vides, puisqu'on n'a des données que là où il y a des boutiques. Une zone peut être vide parce qu'elle est mal desservie, ou parce que c'est un parc ou un quartier de bureaux.
Le CA ne dépend pas que de la distance entre boutiques : l'emplacement et le passage comptent beaucoup plus (voir la Q2). La comparaison avec et sans voisine reste une comparaison de médianes sur des petits groupes.

## Recommandation

Si Delorme veut ouvrir de nouvelles boutiques, les deux zones du nord sont les premières pistes : le nord-est (vers 48,880 ; 2,388) et le nord (vers 48,892 ; 2,312).
Il faut d'abord aller vérifier sur place le passage piéton et l'offre de locaux, puisque c'est le passage qui fait le CA.

On n'a pas trouvé de cannibalisation, donc il n'y a pas de quartier à fuir à cause de nos propres boutiques.
Par contre, le groupe du sud-est est déjà très dense (27 boutiques, une voisine à 250 m en médiane). Une boutique de plus à cet endroit ajouterait peu de nouveaux clients, alors on éviterait d'y ouvrir en priorité.
Pour la même raison, on ne mettrait pas une boutique de rue juste à côté d'une gare Delorme, comme B161 et B149. On ne voit pas de perte, mais la boutique de la gare capte déjà les clients du coin.
