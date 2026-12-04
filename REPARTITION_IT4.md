# Répartition de l'itération 4 (stratégies de groupe)

**Branche** : `iteration4`, créée à partir de `iteration3`. Elle contient toute l'itération 3 (fusionnée à nouveau le 2 décembre, avec la partie B d'Amandine). Quand la branche `iteration3` avancera, la reporter ici (`git merge iteration3`).

**État** : parties A (Soumia), B (Amandine) et C (Vanessa) **écrites** ; `tester-it4` vrai (critères 1 à 4). Relecture et points restants en fin de document.

Question du projet (TP5) : quelle stratégie de ravitaillement (individuelle, groupe fixe, groupe adaptatif) influence la proportion de survivants après 30 jours ?
- **Groupe fixe** : « un groupe de taille fixe est sélectionné aléatoirement parmi les humains disponibles pour partir ravitailler la colonie. Le groupe part ensemble, collecte ensemble et retourne ensemble. Le groupe se défendra ensemble si un zombie est détecté. »
- **Groupe adaptatif** : « un groupe ajuste sa taille en fonction du nombre de zombies repérés autour de la colonie. »

## Qui fait quoi

| Personne | Partie | Fichier | Contenu |
|---|---|---|---|
| Soumia | **A** | `it4_A_groupe_fixe.nls` | groupe fixe : formation aléatoire, trajet, collecte et retour communs, dissolution au retour |
| Amandine | **B** | `it4_B_groupe_adaptatif.nls` | groupe adaptatif : zombies repérés autour de la colonie, règle de taille ; branchements dans ses fichiers `it1_B` et `it2_B` (voir plus bas) |
| Vanessa | **C** | `it4_C_comparaison_tests.nls` | défense collective, plafond de sorties, indicateurs de comparaison, invariants des groupes, `tester-it4`, expérience et script de comparaison : **fait** |

## Partie C (faite)

- **Défense collective** : `proba-defense-effective`. Chaque membre du groupe au contact de l'humain attaqué (lui compris) tente sa défense ; elle échoue seulement si tous échouent : `1 - (1 - proba-defense)^k`. Seul, c'est exactement `proba-defense`. Vérifié sur une copie où `detecter-et-defendre` l'appelle : 0,646 de défenses pour un groupe de 3 avec `proba-defense = 0,3` (0,657 attendu), et résultats de la stratégie individuelle inchangés.
- **Plafond de sorties** : `sortie-autorisee? [ colonie ]`, au plus `plafond-sorties-colonie` (1) sortie simultanée par colonie ; un groupe compte pour une seule sortie (`nb-sorties-en-cours`).
- **Indicateurs de comparaison**, mesurés à chaque tick sans tirage aléatoire (`mesurer-humains-it4`) : `nb-departs`, `nb-departs-groupes`, `nb-retours`, `nb-retours-infectes` (infections introduites dans la colonie), `part-retours-infectes`, `nourriture-par-sortie`, `taille-max-groupe-observee`. Moniteurs « Sorties de groupe » et « Retours infectés ».
- **Invariants des groupes** (branchés dans `liste-invariants-violes`) : aucun groupe en stratégie individuelle ; aucun groupe à la colonie (dissous au retour) ; membres d'un même groupe avec la même colonie, la même mission et le même point ; membres d'un groupe sur la même case.
- **`tester-it4`** et **`tester-it4-pas`** (bouton « Test it4 ») : les trois stratégies sur 20 graines (taille 5), puis individuelle et groupe fixe avec `taille-groupe = 1`, le scénario de défense collective, la non-régression de `tester-it1`. Il dit explicitement ce qui manque (« groupes NON IMPLÉMENTÉS », « défense collective NON BRANCHÉE »).
- **Expérience `it4-comparaison`** (3 stratégies × 100 graines, mêmes graines pour les trois) et **`analyse/comparaison_strategies_it4.py`** : moyennes, intervalle de confiance, **écart apparié** à la stratégie individuelle (graine par graine), figure `figures/it4_comparaison.png`.
- Les tests des itérations 1 à 3 remettent le sélecteur `strategie` sur « individuelle » (leurs références portent sur elle).

**Résultat de départ (stratégie individuelle, 100 graines)** : 88,9 % de survivants (intervalle de confiance ± 1,7 point), 3,6 morts par attaque, **un retour sur trois (33 %) ramène un infecté dans la colonie**, 32,7 unités nettes rapportées par humain parti. C'est la référence à laquelle comparer les groupes.

## Partie A (Soumia), `it4_A_groupe_fixe.nls` : faite (`TESTS_IT4_A.md`)

Les contrats sont écrits en tête du fichier et vérifiés par les invariants de `tester-it4`.
1. `decider-sortie-groupe` : vérifier `sortie-autorisee?` et le stock ; trajet commun (`chemin-vers-ravitaillement`) ; rentabilité pour tout le groupe ; tirer les membres au hasard parmi les humains disponibles ; ration, réservation, même `groupe-id`, même trajet.
2. `deplacer-groupe` : le groupe avance sur la même case ; chacun consomme 1 unité par pas.
3. `collecter-en-groupe`, `dissoudre-groupe` (groupe-id -1 au retour, bilan des sorties).
4. Avec `taille-groupe = 1`, résultats identiques à la stratégie individuelle (critère 1) : ne pas tirer de hasard en plus dans ce cas.

## Partie B (Amandine), `it4_B_groupe_adaptatif.nls` et branchements : faite (`BILAN_IT4_B.md`)

1. `zombies-reperes`, `rayon-reperage`, `taille-groupe-adaptative` : règle à choisir, mesurer (100 graines par variante) et justifier.
2. Dans `detecter-et-defendre` (`it2_B`) : remplacer `proba-defense` par `proba-defense-effective`. **Une ligne** ; aucun résultat ne change en stratégie individuelle (vérifié).
3. Dans `decider-sortie` (`it1_B`) : remplacer le plafond écrit en dur par `sortie-autorisee? origine`, et appeler `decider-sortie-groupe` (A) quand `strategie` n'est pas « individuelle ». À faire ensemble avec Soumia.

## Dépendances

| Ce qu'une partie fournit | À qui | Quand |
|---|---|---|
| `proba-defense-effective`, `sortie-autorisee?`, invariants, `tester-it4` (C) | A et B | disponible |
| Branchements dans `it1_B` et `it2_B` (B) | A (son groupe ne part pas sans eux) | en premier |
| `decider-sortie-groupe`, `deplacer-groupe` (A) | B (même mécanique, autre taille) | milieu d'itération |

## Critères de sortie (`PLAN_ITERATIONS.md`)

1. Avec `taille-groupe = 1`, le groupe fixe donne les mêmes résultats que la stratégie individuelle (20 graines).
2. Le groupe se déplace et se défend ensemble.
3. Invariants vrais pour les trois stratégies.

État actuel de `tester-it4` : critères 1 à 4 et non-régression vrais.

## Pièges

- Toute mesure appelée à chaque tick dans `go` ne doit consommer aucun tirage aléatoire (`foreach sort`, `ask` sur un seul agent).
- `n-of` et `one-of` consomment du hasard : pour le critère 1, ne pas les appeler quand la taille vaut 1.
- Un membre qui disparaît passe par `mourir` ou `transformer` (stock réservé rendu, compteurs tenus).
- Les curseurs `strategie` et `taille-groupe` sont lus pendant `go` : un test qui les change doit les remettre ensuite (`tester-it4` le fait).
- Le nom `plafond-sorties` est déjà une variable locale de `decider-sortie` : le reporter de C s'appelle `plafond-sorties-colonie`.

## Relecture (Vanessa, 2 décembre 2026)

Tests relancés sans interface : `tester-it1` à `tester-it4` vrais, cas ciblés de Soumia vrais, sorties identiques avant et après la fusion de `iteration3`.

**Correction d'harmonisation (validée en équipe).** Le groupe est réduit au nombre de membres que la colonie peut nourrir, avec repli sur la sortie individuelle (détail et cases à cocher pour Soumia dans `TESTS_IT4_A.md`).

**Cause de la famine du groupe fixe (mesurée).** Copie de diagnostic du modèle, compteurs sans tirage aléatoire, 100 graines par variante :
- toute la famine a lieu à la colonie, aucune en route ; en groupe fixe de 5, **100 % des morts de faim surviennent pendant qu'un groupe de la colonie est dehors** ;
- ce n'est pas le partage du point : à partir de 4 membres, chacun rapporte 12 à 18 unités nettes au lieu d'environ 31, mais la colonie reçoit au total autant qu'en stratégie individuelle ;
- c'est le moment du départ : un groupe de 5 prend d'un coup environ 50 unités et, une fois sur vingt, laisse moins d'une journée de vivres. Au repas suivant, tous ceux qui ne peuvent pas manger meurent (règle de famine de `it1_A`).

Test de cause à effet : avec l'obligation de laisser une journée de vivres, la famine du groupe fixe de 5 tombe de 8,7 à 0,4 mort, et les effondrements de 25 à 0 sur 100. Règle appliquée à tous les départs (`vivres-a-laisser`, `it1_B`).

**Comparaison sur 100 graines** (`it4-comparaison`, taille 5, 20 zombies, 30 obstacles, avec la règle des vivres à laisser) :

| | individuelle | groupe fixe | groupe adaptatif |
|---|---:|---:|---:|
| Survivants | 88,0 % | **96,6 %** | 92,2 % |
| Écart apparié à l'individuelle | — | **+8,6 ± 1,6 pts** | +4,2 ± 1,9 pts |
| Morts de famine | 1,9 | 0,2 | 1,0 |
| Simulations avec au moins 20 morts de famine | 5 | 1 | 2 |
| Morts par attaque | 4,1 | 1,1 | 2,0 |
| Part des retours qui ramènent un infecté | 32 % | 5 % | 25 % |
| Nourriture nette par humain parti | 32,7 | 12,4 | 31,9 |

En stratégie individuelle, la règle change 4 graines sur 100 (88,15 → 88,02 humains en moyenne) : `tester-it2` (graine 18) et `tester-it3` (graine 8) diffèrent d'une ou deux unités ; `tester-it1` est identique à la référence.

**Points restants.**
- [x] Famine du groupe fixe : cause mesurée et corrigée (vivres à laisser, voir plus haut).
- [ ] La conclusion « groupe fixe meilleur » dépend de cette règle : à justifier dans le rapport, avec la contrepartie (chaque membre rapporte trois fois moins).
- [x] Le groupe adaptatif est le seul écart significatif ; le rayon de repérage (3) n'a pas été balayé (Amandine). **Balayé (Amandine, `BILAN_IT4_B.md`, expérience `it4-B-rayon`)** : la survie passe de 88,0 % (rayon 0, identique à l'individuelle) à 92,2 % (rayon 3) et 97,4 % (rayon 8), au prix de la nourriture rapportée par humain. Rayon 3 gardé par défaut ; choix à trancher en équipe.
- [ ] Lancé sans interface, une erreur dans le `setup` d'une expérience de test ne s'affiche pas : vérifier que la dernière ligne attendue est bien affichée.
