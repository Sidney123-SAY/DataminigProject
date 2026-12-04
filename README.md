# Maison Delorme : où et comment ouvrir les 8 prochaines boutiques

Projet de fin de module Datamining, B3 à l'ECE Paris, sujet 3.

Maison Delorme a 62 boulangeries à Paris. Sur les 18 ouvertes depuis moins de deux ans, 3 ne marchent pas bien, et la direction doit valider 8 nouvelles ouvertures avec des baux de 9 ans. Ce dépôt contient tout notre travail pour l'aider à décider : le nettoyage des données, une réponse pour chaque question et la synthèse.

L'équipe : Sidney Acuche Yehouessi (nettoyage, Q2 et Q9), Hocine Azouaou (Q3 et Q4), Joan-Steeve (Q5 et Q6), Edouard Aernouts (Q7 et Q8) et Aya Hadj Sadok (Q1 et synthèse).

## Organisation et lancement

Les fichiers d'origine sont dans data/raw et on n'y touche jamais. Le script src/01_nettoyage.py les vérifie et écrit les fichiers propres dans data/clean, et toutes les questions partent de là. Il y a un script par question dans src, les explications dans docs et les résultats dans outputs (les tableaux en csv, les graphiques en png). Chacun a travaillé sur sa branche, et on fusionne dans main avec des pull requests.

Pour tout relancer, il faut installer les librairies avec pip install -r requirements.txt, puis lancer depuis la racine du projet python src/01_nettoyage.py en premier. Ensuite on peut lancer les scripts des questions dans n'importe quel ordre : q2_loyer_potentiel.py, q3_estimation.py, q4_evaluation.py, 04_q5_q6_classification.py, q7-q8_Clustering&analyse.py et q9_carte.py. Le nom du fichier q7-q8 contient un &, donc il faut le mettre entre guillemets dans le terminal.

## Le nettoyage

Le détail de chaque décision est dans docs/journal_nettoyage.md. On est passé de 64 à 59 boutiques. B121 et B152 étaient en double dans le fichier des boutiques, et B152 avait en plus deux séries de ventes différentes : on a gardé celle qui collait au CA de sa fiche. B101, B105 et B121 avaient un CA de -1 € et zéro client tous les mois, ce ne sont pas de vraies ventes donc on les a retirées. Les surfaces à 0 m² et les cases vides ont été remplacées par la médiane, avec une colonne qui garde la trace des valeurs remplacées.

Le CA utilisé partout est ca_moyen_2024, la moyenne des 12 mois de ventes. Attention, le fichier ne couvre que 2024 et pas deux ans, et le loyer fait 31 % du CA en médiane alors qu'en boulangerie c'est plutôt 10 %. Une des deux colonnes n'est sûrement pas dans l'unité annoncée, donc on donne tous les montants dans l'unité du fichier. Ça ne change rien aux corrélations ni aux régressions.

## Les réponses

Q1, les 3 boutiques en difficulté : à compléter.

Q2, le loyer est-il un bon indicateur du potentiel ? (src/q2_loyer_potentiel.py, docs/q2_methode.md). Non. Le loyer explique 18 % des écarts de CA entre boutiques, le passage piéton 67 %. Quand on met les deux dans la même régression, ce que rapportent 1 000 € de loyer en plus passe de 1 308 € à 391 €, donc le loyer suivait surtout le passage. On conseille de compter le passage devant la porte avant de signer et de voir le loyer comme un coût à négocier.

Q3, quel CA pour le local de 95 m² ? (src/q3_estimation.py, docs/q3_methode.md). Avec une régression linéaire sur la surface, le passage et les concurrents, le local (95 m², 4 200 passants par jour, 2 concurrents) ferait environ 18 249 €, donc entre 16 000 et 20 500 € avec l'erreur mesurée en Q4. 1 000 passants de plus rapportent environ 1 209 €, un concurrent de plus en coûte 1 319 €, et 10 m² de plus rapportent 805 €. Les caractéristiques du local restent dans ce qu'on observe déjà dans le réseau, donc on n'extrapole pas, et le R² sur les 59 boutiques est de 0,83.

Q4, de combien se trompe l'estimation ? (src/q4_evaluation.py, docs/q4_methode.md). En validation croisée sur 5 plis, le modèle se trompe en moyenne de 2 249 €, contre 4 492 € si on prédisait juste la moyenne. C'est environ 13 % du CA moyen, bien en dessous des 40 %. Le R² en validation est de 0,70. Par contre il sous-estime les gares, parce qu'il ne connaît pas le type d'emplacement.

Q5, le local a-t-il le profil d'une boutique qui marche ? (src/04_q5_q6_classification.py, résultats dans outputs/tables/resultats_q5_q6.txt). On appelle boutique qui marche une boutique au-dessus du CA médian (16 459 €), ce qui en donne 30 sur 59. On utilise les k plus proches voisins sur la surface, le passage et les concurrents, standardisés pour que le passage ne pèse pas plus que le reste juste parce que ses chiffres sont plus grands. Pour choisir k on a fait une validation croisée répétée, et k = 7 donne le meilleur résultat avec 80 % de bonnes réponses, contre 51 % si on répondait toujours oui. Sur les 7 boutiques qui ressemblent le plus au local, 6 marchent, soit 86 %. Le résultat tient si on change la définition de boutique qui marche : 86 % avec un seuil plus bas et 71 % avec un seuil plus haut.

Q6, combien d'erreurs fait le tri et où mettre le seuil ? (même script). L'AUC est de 0,88, donc le modèle classe bien les boutiques. On a comparé plusieurs seuils de décision avec la matrice de confusion. On garde 0,7 : sur les 59 boutiques, le modèle en signale 20 et se trompe seulement 2 fois parmi elles (précision de 90 %), mais il passe à côté de 12 bonnes boutiques. On accepte ce compromis parce qu'avec un bail de 9 ans, ouvrir une boutique qui ne marche pas coûte beaucoup plus cher que de rater un bon local. Le seuil 0,6 était l'autre choix possible : il rate moins de bonnes boutiques (8) mais laisse passer une erreur de plus (3).

Q7 et Q8, les modèles de boutique et le bon format (src/q7-q8_Clustering&analyse.py, docs/q7_q8_methode.md). Un k-means sur la surface, l'effectif et l'amplitude donne 3 modèles : un petit format à horaires longs (25 boutiques, 69 m², 229 € de CA par m²), un format moyen à horaires courts (13 boutiques, 77 m², 208 € par m²) et un grand format (21 boutiques, 101 m², 173 € par m²). Le grand format vend beaucoup mais rapporte le moins au m². On conseille le petit format à horaires longs, placé dans une rue passante, puisque ce qui sépare les boutiques à CA haut des autres c'est surtout le passage (4 858 piétons par jour contre 2 647).

Q9, ce que montre la carte (src/q9_carte.py, docs/q9_methode.md). DBSCAN trouve deux pôles, 27 boutiques au sud-est et 21 à l'ouest, plus 11 boutiques isolées qui vendent moins. La moitié des boutiques a une autre boutique Delorme à moins de 340 m, mais on ne voit pas de cannibalisation nette. Il reste deux grandes zones vides au nord, d'environ 8 km² chacune, qui sont nos pistes pour les ouvertures après un comptage du passage sur place.

## Synthèse et limites

Les questions 2 à 9 sont maintenant toutes dans main. Il manque la Q1, et la synthèse des 8 ouvertures sera ajoutée dès qu'elle sera fusionnée.

Nos limites : on n'a que 59 boutiques et une seule année de ventes, il y a un doute sur l'unité des montants, le modèle de la Q3 ne connaît pas le type d'emplacement, et les zones vides restent des pistes à vérifier sur le terrain.
