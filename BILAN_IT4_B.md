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

## Contrat pour l'assemblage

La partie A gere la formation, le deplacement, la collecte et la dissolution du groupe. En strategie "groupe adaptatif", sa procedure taille-groupe-voulue doit utiliser taille-groupe-adaptative colonie-origine.

Les branchements de formation et de deplacement propres a la partie A restent a terminer par leur responsable. Le fichier principal et les fichiers A et C ne sont pas modifies dans cette livraison.

## Validation encore attendue

La regle de taille est une proposition testee sur des cas manuels. Les experiences completes sur 100 graines par variante et la justification du choix final restent a faire quand la mecanique de groupe sera disponible dans la version assemblee. Tester-it4 devra alors verifier le fonctionnement collectif et les invariants.

Les tests manuels ne mesurent pas encore l'effet de cette strategie sur les survivants, les ressources ou les retours infectes.
