# Itération 3 — Partie A : déplacement des zombies

Responsable : Soumia. Vérifications exécutées le 1 décembre 2026 avec NetLogo 7.0.4.

## Principe du code

La partie C de Vanessa fournit déjà `zombie-immobile?` et `ticks-sans-bouger`.
`zombie-bloque?` réutilise cet indicateur et exclut un zombie occupé à attaquer.
Quand la direction souhaitée est bloquée, le zombie essaie successivement des virages
à droite et à gauche : 45°, 90°, 135°, puis un demi-tour. Il avance dès qu'un passage est
libre, une seule fois et à sa vitesse habituelle. Les mêmes vérifications traitent les bords.
S'il reste immobile trop longtemps, il essaie ces directions pour se dégager.
S'il est entièrement enfermé, il reste dans son enceinte : aucune téléportation.

Seuls `it3_A_zombies_obstacles.nls` et le branchement dans `avancer-zombie`
(`it2_A_zombies.nls`) changent. Les corrections de Vanessa sur les proies visibles,
les attaques, la prédation, la réservation et les indicateurs sont conservées.
Aucun paramètre de B, compteur de C ou variable du fichier principal n'est ajouté.

## Avant modification

`tester-it3` : invariants vrais sur les 20 graines, aucun zombie sur un obstacle ou hors carte.
Immobilité moyenne affichée : 0,004 %, maximum instantané : 5 %.
Non-régression de l'itération 1 : 20 lignes identiques sur 20.
Le problème initial était donc limité : le but est un contournement local plus direct,
pas de prétendre que le mouvement précédent était inutilisable.

## Après modification

- Obstacle placé devant un zombie : un pas libre de 0,5 patch, sans entrer dans l'obstacle.
- Quatre bords de carte : avance possible sans sortie de carte.
- Enceinte fermée : pas de traversée des obstacles.
- `tester-it3` : 20 graines de 720 ticks, invariants vrais à chaque tick ; aucun zombie sur
  un obstacle ni hors carte ; immobilité moyenne et maximale affichées à 0 %.
- Indicateur de C : zombie enfermé détecté, zombie libre non détecté.
- Non-régression sans zombies : 20 lignes exactement identiques à `results/reference_tester_it1.txt`.
- `tester-it2` : scénarios d'attaque, défense, prédation, protection de la colonie et évolution
  de l'infection vrais ; 20 simulations sans obstacle sans erreur et invariants vrais.

Les sorties complètes sont enregistrées dans `results/tester_it3_A.txt`.
La vérification reproductible (cas ciblés puis tests it3 et it2) est dans
`tests/it3_A_verification.xml`, une expérience BehaviorSpace externe nommée `verification`.
Depuis le dossier du projet, avec le lanceur NetLogo disponible :

```sh
netlogo-headless --model Projet_zombies_base.nlogox --setup-file tests/it3_A_verification.xml --experiment verification --threads 1 --table /tmp/verification_it3_A.csv
```

Dans l'interface, on peut aussi lancer séparément `tester-it3` puis `tester-it2`.
Les tests effacent la simulation en cours. Les paramètres doivent être ceux enregistrés
par défaut dans le modèle de cette branche.

## Limites

C'est un contournement local, sans recherche de chemin : il ne garantit pas de sortir de
chaque labyrinthe ou d'atteindre une proie derrière un mur en U. L'ordre des essais privilégie
la droite en cas d'égalité. Les résultats portent sur les scénarios testés et les 20 graines.
La vitesse était alors de 0,5 patch par tick ; toute augmentation devait faire recontrôler le passage
entre les cases. Elle est passée à 1,25 le 11 décembre : le passage a été recontrôlé, `tester-it3`
ne trouve aucun zombie sur un obstacle ni hors carte, et `tests/it3_A_verification.xml` vérifie
le pas à la vitesse courante (`vitesse-zombie`). Les nouveaux réglages et balayages de la partie B restent à faire.
Les anciennes figures ne sont pas recalculées ici : elles décrivent l'ancien mouvement.
