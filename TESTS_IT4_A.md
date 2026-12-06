# Itération 4 — Partie A : groupe fixe

Responsable : Soumia. Tests exécutés le 1 décembre 2026 avec NetLogo 7.0.4.
Base : squelettes de Vanessa sur iteration4 et fusion du contournement de iteration3.

## Fonctionnement

Quand le stock est bas et qu'une sortie est autorisée, on cherche un trajet rentable pour
l'effectif demandé (ou pour les habitants disponibles s'ils sont moins nombreux).
Chaque membre doit pouvoir collecter plus que deux fois le nombre de pas ; le stock libre,
la capacité individuelle et les provisions avancées par la colonie sont tous pris en compte.
Les unités réservées sont arrondies à l'entier inférieur pour un partage égal simple.
Si la colonie ne peut pas nourrir tout l'effectif, le groupe est réduit au nombre de membres
qu'elle peut nourrir (voir « Correction d'harmonisation » plus bas). Si même deux membres ne
peuvent pas partir, la sortie se fait seule, avec la règle de la stratégie individuelle.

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

## Correction d'harmonisation (Vanessa, 2 décembre 2026)

**Problème.** Dans la version d'origine, un groupe trop cher pour la colonie attendait. Quand le stock baissait, plus personne ne sortait et la colonie mourait de faim. Sur 100 graines (expérience `it4-comparaison`, taille 5), 39 simulations comptaient au moins 20 morts de famine, contre 5 en stratégie individuelle.

**Correction.**
- `decider-sortie-groupe` essaie l'effectif voulu, puis un de moins, jusqu'à 2. Un effectif est retenu si la colonie peut nourrir tous ses membres et si le point reste rentable pour chacun. Le cache des recherches impossibles s'applique à chaque effectif.
- Si aucun groupe d'au moins deux membres ne peut partir, ou si un seul habitant est disponible, l'humain fait une sortie individuelle.
- Pour ce repli, le corps de `decider-sortie` (`it1_B`) devient la procédure `decider-sortie-individuelle`, sans aucun changement de son contenu.
- Aucun tirage aléatoire n'est ajouté.

**Vérifications.**
- `tests/it4_A_cas_groupes.xml` : deux cas ajoutés, vrais.
  - Stock de 10 pour des rations de 4 : groupe réduit à 2 membres, 8 unités prélevées.
  - Stock de 5 : aucun groupe, une sortie individuelle part.
- `tester-it1` à `tester-it4` : tous les critères restent vrais.
  - La stratégie individuelle et `taille-groupe = 1` donnent les mêmes résultats.
  - `tester-it2` et `tester-it3` donnent une sortie identique à celle d'avant la correction.

**Effet sur 100 graines (`it4-comparaison`, 20 zombies, 30 obstacles, taille 5).**

| Groupe fixe | Avant | Après |
|---|---:|---:|
| Survivants | 85,9 % | 88,3 % |
| Morts de famine (moyenne) | 12,3 | 8,7 |
| Simulations avec au moins 20 morts de famine | 39 | 25 |
| Écart apparié à l'individuelle | −2,3 ± 2,6 pts | +0,1 ± 2,4 pts |

Le groupe adaptatif change peu : 92,3 % de survivants, soit +4,1 ± 1,9 points par rapport à l'individuelle.

**À vérifier par Soumia.**
- [x] La règle de réduction te convient : du plus grand effectif au plus petit, repli individuel en dessous de 2.
- [x] Le résultat est cohérent avec tes cas ciblés.

**Suite (même jour) : famine expliquée.** La famine restante ne venait pas du partage du point mais du départ : un groupe de 5 laissait parfois moins d'une journée de vivres, et ceux restés à la colonie mouraient au repas suivant. Correction : `vivres-a-laisser` (`it1_B`), utilisée par `chemin-pour-groupe` (budget du groupe) et par la sortie individuelle. Groupe fixe de 5 sur 100 graines : 96,6 % de survivants, 0,2 mort de famine, 1 effondrement sur 100. Détail de la mesure dans `REPARTITION_IT4.md`.

Cas ajouté dans `tests/it4_A_cas_groupes.xml` : 40 habitants, stock 13 → personne ne part ; stock 14 → une sortie individuelle part.

- [x] À vérifier par Soumia : le budget du groupe (`budget` dans `chemin-pour-groupe`) et la clé du cache, qui inclut maintenant les vivres à laisser.

**À noter pour les tests.** Lancé sans interface, une erreur dans le `setup` d'une expérience BehaviorSpace n'affiche rien : le test s'arrête sans message. Il faut donc vérifier que la dernière ligne attendue s'affiche bien (ici « Stock pour un seul membre : sortie individuelle : true »).

## Validation par Soumia (4 décembre 2026)

Relecture de `decider-sortie-groupe`, `chemin-pour-groupe`, `vivres-a-laisser` et `liberer-reservation`, puis exécution avec NetLogo 7.0.4 sans interface.

**Réduction du groupe : validée.**
- L'ordre est le bon : effectif voulu, puis un de moins, jusqu'à 2 ; on garde le plus grand effectif possible, pas le plus petit.
- Un effectif est refusé pour deux raisons : la colonie ne peut pas le nourrir, ou le point ne peut pas servir chaque membre de façon rentable. Les deux cas réduisent bien le groupe.
- En dessous de 2, le repli passe par `decider-sortie-individuelle`, avec les mêmes contrôles que la stratégie individuelle (seuil, plafond de sorties, vivres à laisser pour 1 partant).
- Les membres ne sont tirés qu'une fois le trajet trouvé : aucune graine n'est consommée par les essais.

**Budget et cache : validés.**
- `budget = stock - vivres-a-laisser (effectif)` compte bien les habitants présents, celui qui décide compris, moins les partants. Un budget négatif arrête la recherche dès la case de départ.
- La clé du cache `(case, effectif, stock, vivres à laisser)` détermine exactement le budget. Les stocks libres des points ne font que baisser pendant le tick, sauf quand une réservation est rendue, et `liberer-reservation` vide alors le cache. Le cache ne change donc aucun résultat.
- Les vivres à laisser doivent bien être dans la clé : à stock égal, si des habitants meurent ou partent dans le même tick, le budget augmente et un groupe peut devenir possible (cas D ci-dessous).
- Remarque mineure, sans effet sur les résultats : `vivres-a-laisser` est calculé deux fois par essai (clé du cache, puis dans `chemin-pour-groupe`). Mettre le budget lui-même dans la clé suffirait.

**Exécutions.**
- `tests/it4_A_cas_groupes.xml` (`cas-groupes`) : les 8 lignes vraies, jusqu'à « Vivres a laisser : depart refuse a 13, sortie seule a 14 : true ».
- `tests/it4_A_verification.xml` (`verification`) : aucune ligne fausse (tester-it4, tester-it3, tester-it2).
- Nouveau fichier `tests/it4_A_validation_soumia.xml` (`validation-soumia`), 4 cas vrais :
  - A. 5 présents, stock 18 : groupe réduit à 4 (le plus grand finançable), 16 unités prélevées.
  - B. Point à 30 unités libres à 3 pas : 30 / 5 = 6 n'est pas rentable, 30 / 4 = 7 l'est, groupe de 4.
  - C. 10 présents, taille 3, stock 13 : sans les vivres, 3 membres partiraient ; avec, groupe de 2.
  - D. 40 présents, stock 13 : échec mis en cache avec 9,5 de vivres ; même tick, 20 présents, même stock : le groupe de 2 part bien.

```sh
netlogo-headless --model Projet_zombies_base.nlogox --setup-file tests/it4_A_validation_soumia.xml --experiment validation-soumia --threads 1 --table /tmp/validation_soumia.csv
```
