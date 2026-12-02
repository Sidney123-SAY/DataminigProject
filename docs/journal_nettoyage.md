# Journal de nettoyage

Les fichiers d'origine sont dans data/raw et ne sont jamais modifiés. Le script src/01_nettoyage.py écrit les versions propres dans data/clean. Au final on passe de 64 à 59 boutiques, et de 768 à 708 lignes de ventes (59 boutiques sur 12 mois).

## Ce qu'on a trouvé et ce qu'on a décidé

Le sujet parle de ventes sur deux ans, mais le fichier ne couvre que les 12 mois de 2024. On l'a juste signalé : on ne peut pas comparer deux années, seulement regarder l'année 2024.

B121 et B152 apparaissent deux fois dans le fichier des boutiques, avec exactement les mêmes informations, et les ventes de B121 sont aussi recopiées deux fois. On a supprimé les copies (64 lignes, puis 62), sinon ces boutiques comptaient double dans les moyennes.

B152 a deux séries de ventes différentes pour les mêmes mois, avec des moyennes de 18 052 € et 17 182 €. On garde la première parce qu'elle est la plus proche du CA de la fiche (17 827 €). De toute façon les deux séries ne diffèrent que d'environ 5 %.

B101, B105 et B121 ont un CA de -1 € dans la fiche, et 1 € avec 0 client tous les mois dans les ventes. Ce ne sont pas des vraies ventes mais des cases remplies faute de données, donc on les a retirées des deux fichiers (62 boutiques, puis 59). Elles ont entre 36 et 136 mois d'ancienneté, donc ce ne sont pas les 3 nouvelles boutiques en difficulté du sujet, on l'a dit à l'équipe de la Q1.

B129, B113 et B159 ont une surface de 0 m², ce qui est impossible. On a mis à la place la surface médiane des boutiques du même type d'emplacement (94 m² en quartier résidentiel, 78 m² en centre commercial), et ajouté une colonne surface_imputee pour les repérer. On a pris la médiane parce qu'elle est moins tirée par les très grands locaux que la moyenne.

Il manquait 3 valeurs dans part_emporter et 3 dans habitants_1km. On les a remplacées par la médiane de la colonne, avec une colonne pour les repérer, parce que supprimer ces boutiques en aurait fait perdre 6 sur 59.

B120 et B154 ont un CA de 9 000 € tout rond dans la fiche. Dans les ventes on trouve 8 964 € et 9 255 €, c'est donc un simple arrondi, mais ça montre que la fiche est moins précise que les ventes. Plus largement, on a comparé pour chaque boutique le CA de la fiche et la moyenne de ses 12 mois de ventes : aucun écart ne dépasse 10 % (entre -4,6 % et +4,0 %).

Pour le CA, on a donc créé la colonne ca_moyen_2024, la moyenne des 12 mois de ventes. Elle est calculée de la même façon pour toutes les boutiques, sans arrondi fait à la main, et c'est celle que tout le groupe utilise.

Le sujet parle de 18 boutiques ouvertes depuis moins de deux ans, mais le fichier n'en contient que 3 (B139, B123 et B149). On n'a pas trouvé d'explication simple, et on ne sait pas à partir de quelle date l'ancienneté est comptée : B139 a 10 mois d'ancienneté mais vend normalement dès janvier 2024. On l'a signalé sans rien corriger.

Enfin, les boîtes à moustaches montrent des valeurs très hautes, surtout pour les 5 gares (beaucoup de passage et un CA au-dessus de 30 000 €). On les a gardées : ce sont de vraies boutiques, pas des erreurs. On vérifie simplement nos résultats avec et sans elles.

## Les unités

On a regardé le minimum, la médiane et le maximum de chaque colonne pour voir si les valeurs avaient du sens. La surface (35 à 130 m², médiane 81), le passage (659 à 18 788 par jour), les concurrents (0 à 7), l'effectif (2 à 6) et l'amplitude (8,1 à 15,3 heures par jour) sont normaux. Le nombre d'habitants est un peu bas pour Paris mais reste utile pour comparer les boutiques entre elles. part_emporter est une proportion : 0,59 veut dire 59 %.

Le vrai problème, c'est que le loyer représente 31 % du CA en médiane, alors que dans une boulangerie c'est plutôt autour de 10 %. Les tickets donnent environ 88 clients par jour, ce qui est peu, alors que le panier moyen (environ 6 €) est normal. Soit le CA et les tickets sont en fait par semaine (en multipliant par 4,3 on retombe sur des chiffres normaux), soit le loyer n'est pas mensuel. On ne peut pas trancher avec les fichiers, donc on n'a rien corrigé. Ça ne change rien aux corrélations, aux régressions ni aux comparaisons entre boutiques, mais les montants présentés à la direction sont donnés dans l'unité du fichier.

## Fichiers produits

data/clean/boutiques_clean.csv contient les 59 boutiques avec ca_moyen_2024, tickets_moyen_2024 et les colonnes qui signalent les valeurs remplacées. data/clean/ventes_clean.csv contient les 708 lignes de ventes. Dans outputs/tables, qualite_donnees.csv résume chaque colonne avant et après nettoyage, et ecarts_ca.csv compare le CA de la fiche et celui des ventes. Les boîtes à moustaches sont dans outputs/figures/nettoyage_boxplots.png.
