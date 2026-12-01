# Itération 4 — Partie A : groupe fixe

Responsable : Soumia. Tests exécutés le 1 décembre 2026 avec NetLogo 7.0.4.
Base : squelettes de Vanessa sur iteration4 et fusion du contournement de iteration3.

## Fonctionnement

Quand le stock est bas et qu'une sortie est autorisée, on cherche un trajet rentable pour
l'effectif demandé (ou pour les habitants disponibles s'ils sont moins nombreux).
Chaque membre doit pouvoir collecter plus que deux fois le nombre de pas ; le stock libre,
la capacité individuelle et les provisions avancées par la colonie sont tous pris en compte.
Les unités réservées sont arrondies à l'entier inférieur pour un partage égal simple.
On ne réduit pas la taille pour financer une sortie : si l'effectif retenu ne peut pas partir,
il attend. C'est un choix à discuter lors de l'harmonisation.

Les membres sont tirés au hasard, reçoivent le même identifiant et le même chemin, puis sont
réunis sur une case de départ commune. Ce rassemblement ne coûte pas de tick de marche :
c'est une simplification dans la zone de la colonie. Le groupe ne commence le trajet qu'au
tick suivant. Le premier membre appelé déplace tous les survivants d'un seul pas ; une variable
`dernier-tick-groupe` empêche un deuxième déplacement ou un nouveau départ dans le même tick.
Chaque membre consomme une unité par pas, collecte une part égale dans la limite de sa capacité,
puis revient par le même chemin. Chacun dépose son reliquat, utilise le bilan de B et quitte le
groupe. Un décès ou une transformation conserve les procédures existantes qui rendent les
réservations. Les survivants peuvent continuer sans chef permanent.

La recherche est un parcours en largeur, comme celui de B. Les recherches impossibles sont
mémorisées pour la même case, le même effectif et le même budget pendant le tick. Ce cache est
vidé au tick suivant ou lorsqu'une réservation est libérée : il évite de refaire le même calcul
pour chaque habitant, sans ajouter de tirages aléatoires.

Avec une taille demandée de 1, le code suit directement la sortie individuelle existante,
sans former de groupe ni tirer de membres au hasard. Cela préserve l'équivalence demandée.

## Branchements à relire avec Amandine et Vanessa

- `it1_B_humains_sorties.nls` : initialiser `dernier-tick-groupe` ; diriger les groupes vers A ;
  utiliser `sortie-autorisee?` de C ; invalider aussi le cache de groupe lors d'une libération.
- `it2_B_infection_defense.nls` : appeler `proba-defense-effective` de C pour la défense collective.
- Fichier principal : déclarer `dernier-tick-groupe` dans humains-own.
- Les règles de réservation, de famine, d'infection, de prédation, la protection des humains
  à la colonie et les compteurs existants restent en place.
- `it4_B_groupe_adaptatif.nls` est inchangé : A appelle sa taille via `taille-groupe-voulue`.
  Le squelette retourne actuellement une taille constante. Le résultat « adaptatif » du test
  ne valide donc PAS une véritable adaptation au danger : cette partie reste à Amandine.

## Résultats des vérifications

Cas ciblés : `tests/it4_A_cas_groupes.xml`, expérience `cas-groupes`.
Formation de trois membres sur cinq, réservations cohérentes, exactement un pas par tick,
mort d'un membre et retour des deux survivants, bilans rentables et dissolution : vrais.
Disparition de tout un groupe : toutes les réservations sont libérées, invariants vrais.
Sortie complète : `results/cas_groupes_it4_A.txt`.

Campagne : `tests/it4_A_verification.xml`, expérience `verification`.
Elle lance `tester-it4`, puis `tester-it3` et `tester-it2`.

- Groupe fixe de taille 1 et stratégie individuelle : 20 simulations exactement identiques.
- Groupes de taille 5 observés, invariants des groupes vrais à chaque tick sur les 20 graines.
- Défense de trois membres : fréquence 0,646 pour 0,657 attendu (tolérance 0,05), test vrai.
- Non-régression sans zombies : 20 lignes identiques sur 20 à la référence de Vanessa.
- Tests it3 : invariants, obstacles, bords et immobilité vrais sur 20 graines.
- Tests it2 : scénarios d'attaque/infection et invariants sur 20 graines vrais.
- Sortie complète : `results/tester_it4_A.txt`.

Premiers résultats, sans régler les paramètres pour favoriser les groupes : sur les 20 graines,
89,75 humains finaux en moyenne pour l'individuelle, contre 84,6 pour le groupe fixe de 5.
Le groupe a moins de morts par attaque (0,5 contre 3,1), mais plus de famine (13,7 contre 1).
Cela ne prouve pas qu'une stratégie est meilleure en général : la contrainte de financement
d'un groupe entier peut empêcher certaines sorties. Ne pas masquer cette contrepartie.
Les balayages de paramètres et la vraie stratégie adaptative restent à faire avec B.
Les anciennes figures de comparaison ne sont pas recalculées ici.

## Rejouer

Depuis le dossier du modèle, avec le lanceur NetLogo disponible :

```sh
netlogo-headless --model Projet_zombies_base.nlogox --setup-file tests/it4_A_cas_groupes.xml --experiment cas-groupes --threads 1 --table /tmp/cas_groupes_it4.csv
netlogo-headless --model Projet_zombies_base.nlogox --setup-file tests/it4_A_verification.xml --experiment verification --threads 1 --table /tmp/verification_it4.csv
```

Dans l'interface : sélectionner « groupe fixe », taille 5, puis Initialisation et Simulation.
Le bouton Test it4 vérifie le contrat de C. Les tests effacent la simulation en cours.
