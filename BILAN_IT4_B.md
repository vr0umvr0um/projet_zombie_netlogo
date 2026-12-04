# Bilan de la partie 4B — Groupe adaptatif

Responsable — Amandine

## Modifications livrees

- it4_B_groupe_adaptatif.nls compte les zombies dans un rayon egal a portee-detection autour de la colonie.
- La taille proposee vaut le minimum entre 1 + le nombre de zombies reperes, taille-groupe et le nombre d'humains disponibles.
- Un humain disponible appartient a la colonie, a la mission "colonie" et un groupe-id de -1. Sans humain disponible, la taille vaut 0.
- it1_B_humains_sorties.nls utilise sortie-autorisee? pour le plafond et appelle decider-sortie-groupe pour les strategies de groupe.
- it2_B_infection_defense.nls utilise proba-defense-effective pour la defense.

## Tests manuels effectues dans NetLogo

| Cas | Resultat obtenu |
|---|---|
| Aucun zombie, 4 humains disponibles, plafond 5 | Taille 1 |
| 2 zombies proches, 4 humains disponibles, plafond 5 | Taille 3 |
| 7 zombies proches, 4 humains disponibles, plafond 5 | Taille 4 |
| 7 zombies proches, plafond 2 | Taille 2 |
| Un seul humain disponible | Taille 1 |
| Aucun humain disponible | Taille 0 |
| Zombies deplaces en dehors du rayon | 0 zombie repere |
| Zombies hors rayon, humains de nouveau disponibles | Taille 1 |

La compilation a reussi. Test it1 et Test it2 ont ete executes par Amandine dans NetLogo.

- Test it1 passe ses criteres automatiques 1 a 4 sur 20 graines. Survie moyenne 1,007, aucune famine, invariants vrais. Les lignes correspondent au precedent bilan transmis.
- Test it2 passe les scenarios d'attaque et d'infection, les invariants sur 20 graines et le cas sans zombie. Aucune erreur d'execution.
- L'identite exacte des chiffres de Test it2 avec la version de depart d'iteration4 reste a verifier a reglages identiques. Les anciens chiffres transmis differaient et ne constituent pas une comparaison controlee de cette modification.

## Integration et Test it4

Apres recuperation de la partie A de Soumia par rebase, son branchement est conserve : les groupes de taille 1 suivent le comportement individuel. taille-groupe-voulue appelle taille-groupe-adaptative colonie-origine en strategie adaptative. La defense utilise proba-defense-effective.

Test it4 execute dans NetLogo termine avec tous ses criteres vrais :
- groupe fixe de taille 1 identique a la strategie individuelle sur 20 graines ;
- groupes de plusieurs humains observes pour les strategies fixe et adaptative ;
- deplacement commun et scenario de defense collective verifies ;
- invariants vrais a chaque tick pour les trois strategies sur 20 graines chacune ;
- reference sans zombie respectee, 20 lignes identiques sur 20.

Sur ces 20 graines, les moyennes d'humains survivants sont 89,75 en individuelle, 84,60 en groupe fixe et 90,75 en groupe adaptatif. Ce test verifie le fonctionnement ; ces moyennes seules ne demontrent pas une superiorite de la strategie adaptative.

## Comparaison des variantes adaptatives

Experience it4-B-variantes, 100 simulations par plafond (3 et 5), 720 ticks, graines 1 a 100 reutilisees pour chaque variante. La regle reste 1 + le nombre de zombies reperes, limitee par le plafond et les humains disponibles. Les deux variantes modifient seulement ce plafond. Configuration de reference : 100 humains, 20 zombies, 4 colonies, 30 obstacles, rayon de reperage egal a portee-detection (3).

Resultats conserves dans results/it4_B_variantes.csv. L'export transmis pour analyse est au format Spreadsheet de BehaviorSpace.

| Mesure moyenne | Plafond 3 | Plafond 5 |
|---|---:|---:|
| Humains vivants a 720 ticks | 92,26 | 92,42 |
| Morts par attaque | 1,96 | 1,89 |
| Morts de famine | 1,15 | 1,02 |
| Retours infectes | 5,69 | 5,75 |
| Nourriture nette par humain revenu | 32,27 | 31,93 |
| Departs de groupes | 4,78 | 4,73 |

Les 200 simulations atteignent 720 ticks avec invariants vrais. Aucune extinction humaine dans les deux series.

## Choix et limites

Le plafond 5 est conserve comme valeur proposee, deja utilisee dans les tests. L'ecart moyen de 0,16 humain entre les plafonds ne demontre pas un avantage etabli ; les essais ne permettent pas de departager clairement les deux variantes.

La regle s'adapte au danger mesure autour de la colonie au moment du depart. Elle ne mesure pas directement le danger sur tout le trajet. Le rayon de reperage est balaye dans la section suivante.

La formation, le trajet et la collecte sont ceux de la partie A ; la defense et les indicateurs sont ceux de la partie C. Les essais verifies portent sur la version assemblee utilisee pendant ces tests.

## Balayage du rayon de reperage

Experience it4-B-rayon : groupe adaptatif, plafond 5, 20 zombies, 30 obstacles, 720 ticks, rayons 0, 1, 2, 3, 5, 8 et 12, graines 1 a 100 pour chaque rayon (memes graines que it4-comparaison). Le rayon est la variable globale reglage-rayon-reperage, egale a portee-detection (3) apres setup ; l'experience la change apres setup (le rayon n'est pas lu pendant setup : la carte de depart est la meme pour tous les rayons). Table brute : results/it4_B_rayon.csv ; synthese : python analyse/rayon_reperage_it4.py, qui ecrit results/it4_B_rayon_synthese.csv.

| Rayon | Survivants (± IC 95 %) | Ecart apparie au rayon 3 (points) | Morts par attaque | Morts de famine | Retours qui ramenent un infecte | Nourriture nette par humain parti | Sorties de groupe |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 88,0 % ± 1,9 | -4,2 ± 1,9 | 4,06 | 1,94 | 32 % | 32,7 | 0 |
| 1 | 89,0 % ± 1,5 | -3,3 ± 1,6 | 3,91 | 1,02 | 31 % | 32,4 | 1,2 |
| 2 | 90,9 % ± 1,5 | -1,3 ± 1,5 | 2,58 | 0,97 | 28 % | 32,2 | 3,3 |
| **3** | **92,2 % ± 1,5** | 0 | 1,99 | 1,01 | 25 % | 31,9 | 4,8 |
| 5 | 94,7 % ± 1,3 | +2,5 ± 1,3 | 1,54 | 0,43 | 17 % | 29,8 | 7,5 |
| 8 | 97,4 % ± 0,7 | +5,2 ± 1,4 | 0,83 | 0,12 | 9 % | 24,3 | 8,6 |
| 12 | 96,9 % ± 0,9 | +4,7 ± 1,4 | 0,94 | 0,20 | 7 % | 17,6 | 10,6 |

Les 700 simulations atteignent 720 ticks avec invariants vrais ; aucune extinction humaine.

Controles :
- rayon 0 : aucun groupe ne se forme et les resultats sont ceux de la strategie individuelle, graine par graine (88,02 humains en moyenne, comme la remesure de 3B) ;
- rayon 3 : 92,24 %, le chiffre du groupe adaptatif dans it4-comparaison (92,2 %).

Lecture :
- La survie augmente avec le rayon jusqu'a 8 : un rayon plus grand repere plus de zombies, donc forme plus souvent des groupes, et plus grands. Les ecarts au rayon 3 sont significatifs pour 0, 1, 5, 8 et 12 (intervalle de l'ecart apparie qui ne contient pas 0), pas pour 2.
- Entre 8 et 12, la difference (0,5 point) n'est pas significative : la survie plafonne vers 97 %, le niveau du groupe fixe de 5 (96,6 % dans it4-comparaison).
- La contrepartie est celle du groupe fixe : la nourriture nette par humain parti baisse (32 a 3, 24 a 8, 18 a 12, 12,4 en groupe fixe). Avec un grand rayon, la regle adaptative se rapproche du groupe fixe : elle forme presque toujours un groupe.
- Le rayon 3 donne donc un groupe adaptatif qui reste proche de la strategie individuelle. La conclusion de la comparaison des strategies (groupe adaptatif entre individuelle et groupe fixe) depend de ce rayon.

Proposition : garder le rayon 3 (portee-detection) comme valeur par defaut, pour une raison de modele et non de resultat : c'est la distance a laquelle un zombie voit un humain, donc le danger immediat a la sortie de la colonie. Un rayon de 8 a 12 patches couvre une grande partie de la carte (33 × 33) et ne mesure plus le danger « autour de la colonie » dont parle le TP5. Le rapport doit presenter le groupe adaptatif avec ce balayage : son avantage sur l'individuelle va de 0 (rayon 0) a +9,4 points (rayon 8) selon le rayon. A trancher en equipe avant de figer la comparaison.
