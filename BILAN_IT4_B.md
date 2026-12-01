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

La regle s'adapte au danger mesure autour de la colonie au moment du depart. Elle ne mesure pas directement le danger sur tout le trajet. Le rayon 3 est repris de portee-detection et n'a pas fait l'objet d'un balayage dans cette partie.

La formation, le trajet et la collecte sont ceux de la partie A ; la defense et les indicateurs sont ceux de la partie C. Les essais verifies portent sur la version assemblee utilisee pendant ces tests.
