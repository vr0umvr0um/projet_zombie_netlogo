# Bilan de l’itération 3B — Paramètres des zombies

Responsable — Amandine

## Méthode

Un paramètre varie à la fois, avec 100 simulations par valeur et les graines 1 à 100. Chaque simulation dure 720 ticks. La référence comporte 100 humains, 20 zombies, 4 colonies et 30 obstacles.

Les essais de vitesse ont été réalisés dans BehaviorSpace. Les résultats de portée et de durée de vie proviennent des séries existantes dans `results/validation_reglages.csv`. Les autres paramètres restent à leur valeur de référence.

## Comparaison des paramètres

| Paramètre | Valeur | Humains vivants en moyenne à 720 ticks | Simulations avec zombies à 720 ticks |
|---|---:|---:|---:|
| Vitesse | 0,25 | 89,92 | 91/100 |
| Vitesse | 0,5 | 88,93 | 91/100 |
| Vitesse | 0,75 | 87,04 | 96/100 |
| Portée | 2 | 92,64 | 86/100 |
| Portée | 3 | 88,93 | 91/100 |
| Portée | 5 | 81,90 | 95/100 |
| Durée de vie | 240 | 94,58 | 7/100 |
| Durée de vie | 480 | 88,93 | 91/100 |
| Durée de vie | 720 | 85,64 | 100/100 |

Aucune extinction humaine n’a été observée dans ces séries. Les invariants sont respectés dans les résultats enregistrés.

Le critère de persistance exige des zombies à 720 ticks dans au moins 50 % des simulations. La durée de 240 ticks échoue à ce critère. Les autres configurations le respectent.

## Immobilité pendant la simulation

La partie C considère un zombie immobile lorsqu’il reste dans un rayon d’un patch pendant 24 ticks, sans humain au contact.

La moyenne est calculée pour chaque simulation sur les ticks 1 à 720 où des zombies sont présents, puis moyennée sur les 100 simulations.

| Vitesse | Part moyenne d’immobiles | Maximum ponctuel | Simulations avec un épisode d’immobilité |
|---|---:|---:|---:|
| 0,25 | 0,0724 % | 100 % | 54/100 |
| 0,5 | 0,0138 % | 16,67 % | 15/100 |
| 0,75 | 0,00454 % | 33,33 % | 8/100 |

L’immobilité moyenne est inférieure à 5 % aux trois vitesses. Des dépassements ponctuels existent. Un pourcentage élevé peut correspondre à un faible effectif restant. À 0,75, le maximum correspond à un zombie immobile parmi trois.

La mesure peut aussi être sensible à la vitesse, puisqu’elle repose sur la distance parcourue dans un intervalle donné.

## Paramètres proposés

Conserver la vitesse à 0,5 patch par tick, la portée à 3 patches et la durée de vie à 480 ticks.

Cette configuration garde des humains et une menace zombie à la fin de la plupart des simulations. Plusieurs configurations respectent les objectifs. Les moyennes observées ne démontrent pas un optimum ni la significativité des écarts.

La vitesse reste un reporter fixe dans `it2_A_zombies.nls`. Aucun curseur supplémentaire n’a été ajouté.

## Points à confirmer avec l’équipe

- Préciser si le seuil de 5 % d’immobilité porte sur la moyenne ou sur le maximum ponctuel. Le critère strict à chaque instant échoue dans certaines simulations.
- Décider si les zombies initiaux conservent tous l’âge zéro, qui provoque une mortalité groupée autour du jour 20.
- Recontrôler les résultats si la partie A modifie le déplacement.

## Vérification finale 

- Compilation réussie.
- Test it1 réussi et référence respectée.
- Test it2 réussi.
- Test it3 réussi.
- Vitesse remise à 0,5.
- Expériences enregistrées dans le modèle et fichiers de résultats conservés.