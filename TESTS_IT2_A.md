# Itération 2 — Partie A : premiers tests

Responsable : Soumia
Date : 18 novembre 2026

> **Mise à jour du 11 décembre 2026** : les zombies sont maintenant éternels (branche `zombies-eternels`). `duree-vie-zombie`, `gain-attaque-zombie`, `nb-zombies-vieux` et `zombie-se-nourrir` n'existent plus. Les mesures ci-dessous qui en dépendent datent d'avant ce changement ; voir le README pour la remesure de `proba-defense`.

Le code des zombies était fourni dans le squelette. Les essais ci-dessous ont été exécutés manuellement dans le Command Center de NetLogo 7.0.4, sans obstacles. Résultats observés sur les captures des essais ; pas de campagne automatique.

| Test | Résultat observé |
|---|---|
| Création | 20 zombies ; âge initial égal à 0 pour tous. |
| Errance et âge | Déplacements observés sans humains ; âge égal à 1 après une action. |
| Vieillesse | Après placement à la durée de vie maximale puis une action : 0 zombie et 20 morts de vieillesse. |
| Poursuite | Un humain immobile à 3 patches ; après deux actions, distance égale à 2 (vitesse : 0,5 patch par action). |
| Défense certaine | Défense à 1 : zombie détruit et compteur augmenté de 1. |
| Infection certaine | Défense à 0 et infection à 1 : humain infecté et une nouvelle infection comptée. |
| Infection impossible | Défense à 0 et infection à 0 : humain sain et aucune nouvelle infection. |
| Deux zombies au contact | Défense à 1, deux passages : 0 zombie et 2 destructions, sans erreur. |

Les agents et compteurs ont été manipulés pour isoler chaque test. Ces états ne constituent pas une simulation complète et ne permettent pas de valider les invariants démographiques.

## Limites et travail restant

- Les tests ne valident pas encore tous les cas, les obstacles ni une simulation complète de 720 ticks sur plusieurs graines.
- Le test avec deux zombies ne vérifie pas que la défense cible toujours le zombie qui attaque : ce point reste à examiner avec B.
- Les appels à setup-zombies et zombie-agir restent commentés dans le fichier principal ; leur activation et le branchement de evoluer-infection dans humain-agir restent à intégrer avec B.
- Les probabilités extrêmes servent aux tests. Valeurs de départ à rétablir avant les essais normaux : proba-defense 0.3, proba-infection 0.5, portee-detection 3 ; nb-obstacles 0 pour cette itération.

## Mise à jour après l'assemblage des itérations 1 et 2

Les points ci-dessus ont évolué depuis ces premiers essais ; le texte d'origine est conservé tel quel.

- **Réglé** : `setup-zombies` et `zombie-agir` ne sont plus commentés dans le fichier principal, et `evoluer-infection` est branché dans `humain-agir` (partie B).
- **Réglé** : le test est maintenant automatique. `tester-it2` (bouton « Test it2 ») reprend les scénarios d'attaque et d'issue de l'infection, puis lance 20 simulations de 720 ticks, avec invariants vérifiés à chaque tick ; il n'y a plus de limite « pas de campagne automatique ».
- **Valeurs de départ** : `proba-defense` est maintenant **0,125** et non plus 0,3 ; `proba-infection` (0,5) et `portee-detection` (3) sont inchangées ; `nb-obstacles = 0` est appliqué par le test de l'itération 2.
- **Réglé (branche `correction-iteration1-iteration2`)** : la défense ciblait le zombie le plus proche au contact, pas forcément celui qui attaque. Le zombie se passe maintenant en argument (`detecter-et-defendre [ attaquant ]`) : une défense réussie détruit l'attaquant.

## Vérification avec des zombies éternels (Vanessa, 11 décembre 2026)

Les essais ci-dessus ont été rejoués en headless sur la branche `zombies-eternels` (`tests/it2_A_zombies.xml`) :

| Test | Résultat |
|---|---|
| Création | 20 zombies. |
| Errance | Les 20 zombies bougent après une action, aucun ne disparaît. |
| Éternels (remplace « Vieillesse ») | Après 2 000 actions sans humain : toujours 20 zombies, aucun détruit. |
| Poursuite | Humain en sortie à 3 patches ; après deux actions, distance égale à 3 − 2 × vitesse (0,5 à la vitesse 1,25). |
| Défense certaine | Zombie détruit, compteur à 1, aucun infecté. |
| Infection certaine | Humain infecté, une nouvelle infection comptée, zombie toujours là. |
| Infection impossible | Humain sain, aucune nouvelle infection. |
| Deux zombies au contact | Défense à 1, deux passages : 0 zombie et 2 destructions, sans erreur. |
| Infectés non repérés (nouveau) | Deux infectés en sortie, l'un au contact, l'autre à 2 patches, mort à 1 et défense à 0 : aucun n'est attaqué ni poursuivi. |

L'ordre de `zombie-agir` est inchangé : attaque au contact, puis poursuite, puis errance. Seuls le vieillissement et la mort de vieillesse ont été retirés.

