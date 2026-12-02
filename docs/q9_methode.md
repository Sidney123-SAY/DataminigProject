# Question 9 : ce que montre la carte des boutiques

## La question

En regardant la carte, on veut savoir trois choses : est-ce que les boutiques se concentrent quelque part, est-ce que certaines se font concurrence entre elles, et est-ce qu'il reste des zones sans boutique Delorme. On travaille sur les 59 boutiques gardées après le nettoyage, avec le CA moyen de 2024. Tout est dans src/q9_carte.py.

## Ce qu'on a fait

D'abord on a transformé la longitude et la latitude en coordonnées x et y en kilomètres, avec comme origine le centre des boutiques (latitude 48,85068 et longitude 2,33745). Un degré de latitude fait environ 111 km, mais un degré de longitude est plus court à Paris, donc on le multiplie par cos(latitude), environ 0,66. Il fallait le faire parce que les méthodes qui suivent mesurent des distances, et une distance en degrés ne veut rien dire. Les boutiques tiennent dans un rectangle d'environ 10 km sur 8 km (q9_carte_boutiques.png).

Pour la concurrence entre nos boutiques, on a cherché avec NearestNeighbors la boutique Delorme la plus proche de chacune. La distance médiane est de 340 m, la plus petite de 69 m (B138 et B161) et la plus grande de 3,8 km. On a trouvé 50 paires de boutiques à moins de 500 m l'une de l'autre (q9_paires_moins_500m.csv).

On a ensuite comparé le CA médian des boutiques qui ont une autre boutique Delorme proche avec celui des autres. Sur toutes les boutiques, celles qui ont une voisine proche vendent un peu plus : +667 € à 300 m, +1 319 € à 500 m et +2 687 € à 800 m. Sans les gares, c'est -926 € à 300 m, puis +1 078 € à 500 m et +2 629 € à 800 m. Le détail avec le nombre de boutiques de chaque groupe est dans q9_cannibalisation.csv.

Pour les concentrations, on a utilisé DBSCAN sur x et y, sans standardiser puisque les deux colonnes sont déjà en km. On a pris min_samples = 4, deux fois le nombre de colonnes. Pour eps, on a tracé la distance de chaque boutique à son 4e voisin, triée (q9_courbe_k_voisins.png). La courbe monte doucement jusqu'à environ 1 km puis décolle d'un coup (1,21 km, 1,46 km, puis jusqu'à 4,5 km), donc on a choisi eps = 1 km.

Pour les zones vides, on a posé une grille de points espacés de 500 m sur le rectangle des boutiques (340 points), et calculé pour chaque point la distance à la boutique la plus proche. Un point à plus de 1,5 km de toute boutique compte comme vide, et on a regroupé les points vides qui se touchent pour en faire des zones.

## Ce qu'on a vérifié

Le seuil de 500 m est arbitraire, donc on a refait la comparaison à 300 m et à 800 m. Les 5 gares ont un CA très au-dessus des autres et pouvaient fausser les médianes, donc on a tout refait sans elles. Pour DBSCAN, on a relancé avec eps = 0,8, 0,9 et 1,2 km : on retrouve toujours les deux mêmes groupes principaux, et seul le nombre de points de bruit change vraiment (de 6 à 18). À 0,9 km le groupe de l'ouest se coupe en deux.

On a aussi regardé les deux paires les plus proches, qui sont à chaque fois une boutique de rue collée à une gare (B161 à 69 m de B138, B149 à 102 m de B136). B149 a un CA faible (9 767 €) mais aussi très peu de passage (2 290 piétons par jour), donc son CA s'explique par son passage et pas par la gare d'à côté.

## Les résultats

Les boutiques se concentrent en deux endroits (q9_carte_dbscan.png). Au sud-est il y a 27 boutiques, surtout des rues passantes et des quartiers résidentiels avec 2 gares, un CA médian de 16 812 € et une voisine à 250 m en médiane. À l'ouest il y a 21 boutiques, surtout des rues passantes, avec un CA médian de 16 007 € et une voisine à 340 m. Les 11 autres boutiques sont isolées, et elles vendent moins (13 948 € de CA médian) avec aussi moins de passage.

Pour la concurrence entre nos boutiques, on ne voit pas de cannibalisation. Les boutiques qui ont une voisine Delorme proche ne vendent pas moins que les autres, plutôt plus à 500 m et 800 m. À 300 m sans les gares l'écart s'inverse, mais il reste petit et il change de signe selon le seuil. Le plus probable, c'est que les boutiques proches les unes des autres sont dans des quartiers passants, et que ça compense le partage des clients.

Il reste deux grandes zones sans boutique, toutes les deux au nord (q9_carte_zones_vides.png et q9_zones_vides.csv). La première est au nord-est, vers la latitude 48,880 et la longitude 2,388, sur environ 8 km², avec un point à 2,3 km de la boutique la plus proche. La deuxième est au nord, au-dessus du groupe de l'ouest, vers 48,892 et 2,312, sur environ 8 km² aussi, avec un point à 2,7 km. Il y a aussi deux petites zones au sud-ouest et au sud-est, mais ce sont surtout des coins du rectangle étudié, donc on ne les compte pas comme de vraies pistes.

## Limites et recommandation

On ne connaît ni le passage ni la population dans les zones vides, puisqu'on n'a des données que là où il y a des boutiques. Une zone peut être vide parce qu'elle est mal desservie, ou parce que c'est un parc ou un quartier de bureaux. Et la comparaison avec ou sans voisine reste une comparaison de médianes sur des petits groupes.

Si Delorme veut ouvrir de nouvelles boutiques, les deux zones du nord sont les premières pistes, à vérifier sur place en comptant le passage piéton, puisque c'est lui qui fait le CA. On n'a pas trouvé de quartier à fuir à cause de nos propres boutiques, mais le groupe du sud-est est déjà très dense, donc on éviterait d'y ouvrir en priorité. Pour la même raison, on ne mettrait pas une boutique de rue juste à côté d'une gare Delorme, comme B161 ou B149.
