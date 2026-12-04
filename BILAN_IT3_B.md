# Bilan de l’itération 3B — Paramètres des zombies

Responsable — Amandine

## Méthode

Un paramètre varie à la fois, avec 100 simulations par valeur et les graines 1 à 100. Chaque simulation dure 720 ticks. La référence comporte 100 humains, 20 zombies, 4 colonies et 30 obstacles, en stratégie individuelle. Les invariants sont vérifiés à chaque tick.

Les chiffres ci-dessous sont ceux du modèle actuel (contournement des obstacles de la partie 3A, règle des vivres à laisser). Ils ont été remesurés le 2 décembre 2026 (`results/it3_B_remesure.csv`) ; les trois vitesses ont été relancées telles quelles avec les expériences `it3-vitesse-*` (`results/it3_vitesse_*.csv`). Les chiffres de la première version de ce bilan (ancien déplacement, 29 novembre) sont rappelés pour comparaison.

## Comparaison des paramètres

| Paramètre | Valeur | Humains vivants à 720 ticks (± IC 95 %) | Première mesure | Simulations avec zombies à 720 ticks | Première mesure |
|---|---:|---:|---:|---:|---:|
| Vitesse | 0,25 | 90,03 ± 1,9 | 89,92 | 87/100 | 91/100 |
| Vitesse | **0,5** | **88,02 ± 1,9** | 88,93 | **95/100** | 91/100 |
| Vitesse | 0,75 | 85,37 ± 2,0 | 87,04 | 96/100 | 96/100 |
| Portée | 2 | 92,79 ± 1,1 | 92,64 | 90/100 | 86/100 |
| Portée | **3** | **88,02 ± 1,9** | 88,93 | **95/100** | 91/100 |
| Portée | 5 | 80,42 ± 2,3 | 81,90 | 96/100 | 95/100 |
| Durée de vie | 240 | 94,50 ± 1,1 | 94,58 | 9/100 | 7/100 |
| Durée de vie | **480** | **88,02 ± 1,9** | 88,93 | **95/100** | 91/100 |
| Durée de vie | 720 | 84,37 ± 1,9 | 85,64 | 100/100 | 100/100 |

Aucune extinction humaine ; invariants vrais à chaque tick dans toutes les simulations.

Le critère de persistance exige des zombies à 720 ticks dans au moins 50 % des simulations. Seule la durée de vie de 240 ticks échoue à ce critère. Les écarts avec la première mesure restent dans l’intervalle de confiance (au plus 1,7 humain) : les conclusions ne changent pas.

Chaque paramètre agit dans le sens attendu : des zombies plus lents, qui voient moins loin ou qui vivent moins longtemps laissent plus de survivants. L’effet le plus fort est celui de la portée (12 humains d’écart entre 2 et 5).

## Immobilité pendant la simulation

La partie C considère un zombie immobile lorsqu’il reste dans un rayon d’un patch pendant 24 ticks, sans humain au contact. La moyenne est calculée pour chaque simulation sur les ticks où des zombies sont présents, puis moyennée sur les 100 simulations.

| Vitesse | Part moyenne d’immobiles | Maximum ponctuel | Simulations avec un épisode | Avant le contournement : moyenne | maximum | épisodes |
|---|---:|---:|---:|---:|---:|---:|
| 0,25 | 0 % | 0 % | 0/100 | 0,0724 % | 100 % | 54/100 |
| 0,5 | 0 % | 0 % | 0/100 | 0,0138 % | 16,67 % | 15/100 |
| 0,75 | 0 % | 0 % | 0/100 | 0,00454 % | 33,33 % | 8/100 |

Avec le contournement de la partie A, aucun zombie n’est immobile, à aucun instant, aux trois vitesses. Le critère de fin (moins de 5 % de zombies immobiles) est rempli au sens le plus strict, à chaque instant : la question « seuil moyen ou maximal » de la première version ne se pose plus.

Les mesures d’avant le contournement sont résumées dans `results/it3_immobilite_avant_contournement.csv`. Les tables tick par tick d’où elles venaient (17 Mo au total, dont 11,5 Mo pour la vitesse 0,5) ont été retirées du dépôt : les expériences `it3-vitesse-*` calculent maintenant la moyenne et le maximum sur la simulation (`immobilite-moyenne-pct`, `immobilite-max-pct`), une ligne par simulation.

## Paramètres proposés

Conserver la vitesse à 0,5 patch par tick, la portée à 3 patches et la durée de vie à 480 ticks.

Cette configuration garde des humains et une menace zombie à la fin de 95 % des simulations. Plusieurs configurations respectent les objectifs ; les moyennes observées ne démontrent pas un optimum. Le choix est celui d’un intermédiaire : la portée 3 et la durée 480 sont au milieu des valeurs testées, et la vitesse 0,5 rend le zombie deux fois plus lent que l’humain, qui peut donc fuir.

## Relancer les expériences

La vitesse n’est pas un curseur : c’est la variable globale `reglage-vitesse-zombie`, mise à 0,5 par `setup` (`appliquer-parametres-zombies`, `it3_B`). Les tests n’ont donc rien à remettre. Les expériences `it3-vitesse-025`, `it3-vitesse-05` et `it3-vitesse-075` la changent après `setup` et se relancent telles quelles, sans modifier le code :

```bash
"C:/Program Files/NetLogo 7.0.4/runtime/bin/java" -cp "C:/Program Files/NetLogo 7.0.4/app/*" org.nlogo.headless.Main --model Projet_zombies_base.nlogox --experiment it3-vitesse-025 --threads 8 --table results/it3_vitesse_025.csv
```

`setup` ne lit pas la vitesse : à graine égale, la carte de départ est la même aux trois vitesses.

## Points restants

- Les zombies initiaux ont tous l’âge zéro, ce qui provoque une mortalité groupée autour du jour 20 : à décider avec l’équipe.

## Vérification finale

- Compilation réussie.
- `tester-it1` identique à la référence, `tester-it2`, `tester-it3` et `tester-it4` vrais, sorties identiques à celles d’avant le changement de la vitesse en variable globale.
- Les trois expériences `it3-vitesse-*`, relancées sans modification, redonnent les chiffres de la remesure.
