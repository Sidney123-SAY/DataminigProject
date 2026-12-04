
# Q1 - Diagnostic des boutiques récentes

## Objectif

Identifier les facteurs potentiels de sous-performance des boutiques récentes de Maison Delorme.

## Méthodologie

Nous avons utilisé le fichier boutiques_clean.csv contenant 59 boutiques après nettoyage.

Nous avons séparé les boutiques en deux groupes :
- 3 boutiques récentes (moins de 24 mois).
- 56 boutiques anciennes (24 mois et plus).

Nous avons comparé les moyennes des différents indicateurs avec Python et Pandas.

## Résultats

| Indicateur | Récentes | Anciennes | Écart |
|---|---:|---:|---:|
| CA moyen | 14830,67 | 17336,98 | -14,46 % |
| Surface | 70,67 | 82,57 | -14,42 % |
| Loyer | 4399,67 | 5584,12 | -21,21 % |
| Passage piéton | 3064 | 4756,14 | -35,58 % |
| Concurrents | 1,67 | 2,46 | -32,37 % |
| Effectif | 2,67 | 3,95 | -32,43 % |
| Amplitude horaire | 12,47 | 12,38 | +0,73 % |

## Analyse individuelle

- B149 : CA faible, passage piéton limité, loyer élevé et trois concurrents.
- B123 : faible passage piéton, petite surface et effectif réduit.
- B139 : CA supérieur à la médiane du réseau, passage piéton important et surface plus grande.

## Conclusion

Les boutiques récentes réalisent en moyenne un chiffre d'affaires inférieur de 14,46 % à celui des boutiques anciennes.

Le passage piéton présente l'écart le plus important (-35,58 %). La surface et les effectifs constituent également des facteurs potentiels de sous-performance.

L'ancienneté seule ne suffit pas à expliquer les difficultés commerciales.

## Limites

- Seulement 3 boutiques récentes sont disponibles, contre 18 annoncées dans le sujet.
- Une boutique récente n'est pas nécessairement en difficulté.
- La médiane du CA (16459) est une référence comparative et non un seuil de rentabilité.
- Les montants sont exprimés dans l'unité du fichier.
- La taille de l'échantillon ne permet pas d'établir une relation de causalité.

## Recommandations

Privilégier les emplacements à fort passage piéton, adapter la surface et les effectifs au potentiel commercial et évaluer le loyer par rapport au CA prévisionnel.

## Graphiques

![CA des boutiques récentes](../outputs/figures/q1_ca_boutiques_recentes.png)

![Comparaison des groupes](../outputs/figures/q1_comparaison_groupes.png)

## Exécution

python src/q1_diagnostic.py
