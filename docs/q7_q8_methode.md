
# Questions 7 et 8 : combien de modèles de boutique, et quel format reproduire ?

## La question

La question 7 demande combien de « modèles » de boutique il y a dans le réseau. La question 8 demande, pour chaque modèle, quel est le bon format (surface, effectif, amplitude horaire) à reproduire pour les prochaines ouvertures.

Au départ, on voulait simplement classer les boutiques en « CA bas » et « CA haut ». On a abandonné cette idée : si on fixe les groupes à l'avance, on ne découvre rien, et regrouper les boutiques selon leur CA revient juste à couper le CA en deux. On a donc d'abord regroupé les boutiques selon leur format, puis regardé quel format vend le mieux.

On travaille sur les 59 boutiques gardées après le nettoyage, avec le CA moyen de 2024. Les montants sont donnés dans l'unité du fichier.

## Ce qu'on a fait

On a utilisé un k-means sur trois colonnes qui décrivent le format d'une boutique : la surface, l'effectif et l'amplitude horaire. Le CA n'est pas dans ces colonnes, puisque c'est ce qu'on veut expliquer ensuite.

Avant le k-means, on a standardisé les trois colonnes. Elles n'ont pas la même unité (35 à 130 m², 2 à 6 personnes, 8 à 15 heures) : sans ça, la surface aurait écrasé les deux autres dans le calcul des distances.

Pour choisir le nombre de groupes, on a lancé le k-means pour k allant de 1 à 7 et noté l'inertie et le score de silhouette :

| k | Inertie | Silhouette |
|---|---|---|
| 1 | 177,0 | - |
| 2 | 107,2 | 0,330 |
| 3 | 77,4 | 0,329 |
| 4 | 62,7 | 0,278 |
| 5 | 50,7 | 0,304 |

L'inertie baisse beaucoup jusqu'à k = 3, puis beaucoup moins (coude). La silhouette est à égalité entre 2 et 3 groupes. Dans ce cas, c'est l'usage qui tranche : 3 groupes donnent un format de plus à comparer, ce qui est plus utile pour décider des ouvertures. On a donc retenu k = 3 (graphique `q7_coude_silhouette.png`).

Pour la question 8, on a fait le portrait de chaque groupe avec des médianes (moins sensibles aux gares que les moyennes) et on a ajouté le CA par m² et le CA par euro de loyer. Un grand format qui vend beaucoup n'est pas forcément rentable s'il coûte aussi beaucoup.

## Ce qu'on a vérifié

- Le k-means est relancé 10 fois avec des départs différents, et on garde le meilleur (`n_init=10`). `random_state=42` permet de retrouver exactement les mêmes groupes à chaque lancement.
- On a regardé comment les boutiques à CA bas et à CA haut (coupées à la médiane du CA) se répartissent dans chaque groupe :

| Modèle | CA bas | CA haut |
|---|---|---|
| Petit, horaires longs | 18 | 7 |
| Moyen, horaires courts | 6 | 7 |
| Grand | 5 | 16 |

- On a aussi regardé les types d'emplacement de chaque groupe. Le petit format est surtout en rue passante (15 boutiques sur 25). Les deux autres sont plus mélangés. Les 5 gares sont réparties dans les trois groupes, donc aucun groupe n'est juste « le groupe des gares ».

## Les résultats

Il y a 3 modèles de boutique :

| Modèle | Boutiques | Surface | Effectif | Amplitude | CA médian | CA par m² | CA par euro de loyer | Passage médian |
|---|---|---|---|---|---|---|---|---|
| Petit, horaires longs | 25 | 69 m² | 3 | 13,5 h | 14 937 € | 229 € | 3,32 | 2 848 |
| Moyen, horaires courts | 13 | 77 m² | 4 | 10,3 h | 19 389 € | 208 € | 2,86 | 7 065 |
| Grand | 21 | 101 m² | 5 | 12,7 h | 18 585 € | 173 € | 2,93 | 3 476 |

Le grand format fait un gros CA (16 boutiques sur 21 sont « CA haut »), mais c'est le moins rentable au m².
Le petit format à horaires longs vend le moins, mais il a le meilleur CA par m² et par euro de loyer.
Le format moyen vend le plus, mais c'est aussi celui qui a de loin le plus de passage (7 065 piétons par jour en médiane). Son CA vient donc surtout de son emplacement.

Quand on compare directement les boutiques à CA haut et à CA bas, la surface (93 contre 71 m²) et l'effectif (4 contre 3) changent un peu, l'amplitude pas du tout (12,6 contre 12,7 h). La vraie différence, c'est le passage : 4 858 contre 2 647 piétons par jour. Ça rejoint la question 2.

## Conclusion et recommandation

Le format à reproduire est le petit format à horaires longs (environ 70 m², 3 personnes, 13,5 h d'ouverture par jour) : c'est lui qui rapporte le plus par m² et par euro de loyer. Pour qu'il fasse aussi un bon CA, il faut le placer là où le passage est fort, puisque c'est le passage qui fait la différence entre les boutiques à CA haut et à CA bas.

Le grand format est à réserver aux emplacements très passants, où son CA plus élevé compense son loyer.

Limites : on n'a que 59 boutiques, et la silhouette (0,33) montre que les groupes ne sont pas très nettement séparés : ce sont des tendances, pas des catégories strictes. Le choix entre 2 et 3 groupes s'est fait sur un critère d'usage, puisque les deux indicateurs ne départageaient pas clairement.