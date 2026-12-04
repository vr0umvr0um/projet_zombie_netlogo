# Répartition de l'itération 3 (environnement / zombie)

**Branche** : `iteration3`, recréée à partir des corrections des itérations 1 et 2 (branche `correction-iteration1-iteration2`, voir `CORRECTIONS_IT1_IT2.md` : colonie protégée, calibrage, validation des réglages). Les anciennes branches `iteration3` et `iteration3-corrigee` ont été supprimées.

**État** : parties A (Soumia), B (Amandine) et C (Vanessa) **écrites** ; relecture et points restants en fin de document.

Décision de l'équipe : **chaque personne garde la même lettre à chaque itération**. Il n'y a donc pas de rotation. Reste à valider ensemble la définition de « zombie immobile » et le calendrier (voir « À trancher »).

## Qui fait quoi

| Personne | Partie | Fichier | Contenu à l'itération 3 |
|---|---|---|---|
| Soumia | **A** | `it3_A_zombies_obstacles.nls` | déplacement des zombies autour des obstacles et des bords |
| Amandine | **B** | `it3_B_zombies_parametres.nls` | paramètres des zombies : vitesse, portée, durée de vie, revalidation de `proba-defense` |
| Vanessa | **C** | `it3_C_indicateurs_tests.nls` | indicateurs spatiaux, invariants, `tester-it3`, courbes et carte de densité |

Continuité avec les itérations 1 et 2 :
- **Soumia** a écrit le code des zombies (création, errance, poursuite, attaque) et ses premiers tests : elle connaît `zombie-agir`, `avancer-zombie` et `case-franchissable?`, ce qu'il faut pour les faire contourner des obstacles.
- **Amandine** a écrit les sorties, les trajets et la défense : elle connaît l'équilibre entre les paramètres (règle de rentabilité des sorties, plafond, défense et infection), utile pour régler ceux des zombies.
- **Vanessa** a écrit les indicateurs, les invariants et les tests des deux itérations, dont la version pas à pas : même rôle ici.

Deux liens à exploiter : le contournement d'obstacle peut réutiliser le calcul de trajet d'Amandine (`chemin-vers-ravitaillement`, `it1_B_humains_sorties.nls`), donc Soumia et Amandine se parlent tôt ; Soumia et Vanessa se mettent d'accord le premier jour sur la définition d'un zombie immobile.

## Comprendre tout le modèle sans rotation : la relecture croisée

Le plan souhaitait que chacune comprenne tout le modèle pour l'oral du 16 décembre. Sans rotation, une relecture croisée y répond, sans retarder l'itération :

| La partie de | est relue par |
|---|---|
| Soumia (A) | Amandine |
| Amandine (B) | Vanessa |
| Vanessa (C) | Soumia |

La relecture se fait dans les deux jours qui précèdent la séance d'assemblage. Elle vérifie : le fichier compile ; `tester-it1` redonne les lignes de `results/reference_tester_it1.txt` ; les commentaires permettent de comprendre la logique sans l'auteure. La relectrice doit pouvoir expliquer la partie qu'elle a relue. À la répétition de l'oral, chacune présente l'itération en s'appuyant sur la partie qu'elle a relue plutôt que sur la sienne.

## Contenu de chaque partie

### A : `it3_A_zombies_obstacles.nls` (le plus de code)
1. **Mesurer d'abord** : avec `nb-obstacles = 30`, y a-t-il vraiment des zombies coincés ? (Compter les zombies dont la position n'a pas changé depuis 24 ticks, sur 20 graines.) Ne corriger que ce qui est mesuré.
2. Définir `zombie-bloque?` (à convenir avec C, voir « À trancher »).
3. Écrire `contourner-obstacle` (essayer gauche puis droite, glisser le long de l'obstacle, ou réutiliser le calcul de trajet de la partie B) et l'appeler depuis `avancer-zombie` (`it2_A_zombies.nls`).
4. Gérer les bords de la carte (le monde n'est pas torique).
5. Attention au temps de calcul : un calcul de trajet par zombie et par tick ralentirait beaucoup : ne l'appeler que si le zombie est bloqué.

### B : `it3_B_zombies_parametres.nls` (le plus d'expériences)
1. `proba-defense = 0,125` **a déjà été revalidée avec 30 obstacles** (`it2-calibration-defense`, 0 et 30 obstacles, 100 graines par valeur) : depuis que la colonie protège ses habitants, le critère est rempli pour toutes les valeurs de 0 à 0,5. Point de départ des balayages : `results/validation_reglages.csv` (effet de chaque curseur, dont `portee-detection` et `duree-vie-zombie`). Constat à traiter : les 20 zombies du départ ont tous l'âge 0 et meurent ensemble au jour 20 (`figures/it2_courbes.png`, `figures/it3_courbes.png`).
2. **Balayage un paramètre à la fois**, 100 simulations par valeur (avec 10 ou 20, le résultat bascule d'une valeur à l'autre) : vitesse des zombies (0,25 ; 0,5 ; 0,75), `portee-detection` (2 ; 3 ; 5), `duree-vie-zombie` (240 ; 480 ; 720).
3. Décider si `vitesse-zombie` devient un curseur (le reporter est dans `it2_A_zombies.nls` : à coordonner avec A).
4. Consigner les résultats (tableaux, niveau de certitude, limites) pour le rapport.

Pour démarrer les balayages : les expériences existantes (`it1-stabilite`, `it2-courbes`, `it1-reglage-taux-naissance`) servent de modèle (menu Tools > BehaviorSpace de NetLogo). En ligne de commande, la commande est dans le README. Méthode à reprendre : critères choisis avant les mesures, même nombre de simulations par case, tableaux complets.

### C : `it3_C_indicateurs_tests.nls` (le plus de tests) : **fait**
1. [x] `nb-zombies-sur-obstacle` (vaut toujours 0), `nb-zombies-hors-carte`, `nb-zombies-immobiles`, `part-zombies-immobiles`, `zombie-immobile?`. **Immobile** : le zombie est resté à moins d'**1 patch** d'un même point pendant **24 ticks**, sans proie au contact (un zombie qui attaque ne compte pas). Le rayon d'un patch compte aussi un zombie coincé qui tourne dans sa case ou fait des allers-retours. Mesuré à chaque tick par `mesurer-zombies-it3`, appelé dans `go`, **sans aucun tirage aléatoire** : `tester-it1` et `tester-it2` sont inchangés.
2. [x] `liste-invariants-zombies-violes` (aucun zombie sur un obstacle ni hors carte), branchée dans `liste-invariants-violes` (`it1_C`).
3. [x] `tester-it3` et `tester-it3-pas` (bouton « Test it3 », arrêtable), moniteurs « Zombies immobiles » et « Zombies sur obstacle ». Le test vérifie aussi l'indicateur (un zombie enfermé par des obstacles est immobile, un zombie libre jamais) et la **non-régression** : sans zombie, `tester-it1` redonne les 20 lignes de `results/reference_tester_it1.txt`.
4. [x] Expériences `it3-courbes` et `it3-densite`, variable de patch `passages-zombies`, script `analyse/carte_densite_it3.py`, figures `figures/it3_courbes.png` et `figures/it3_carte_densite.png`.

**Premiers résultats (mouvement actuel des zombies, avant la partie A)** : sur 20 graines, aucun zombie sur un obstacle ni hors carte, invariants vrais à chaque tick, **0,004 % de zombies immobiles en moyenne** (5 % au pire instant). Le bord de la carte reçoit 12,5 % des passages pour 11,8 % de la surface. **Avec 30 obstacles, le demi-tour actuel suffit déjà** : la partie A peut se concentrer sur la qualité du contournement (poursuite qui bute sur un obstacle) plutôt que sur des zombies coincés.

## Dépendances et points de contact

| Ce qu'une partie fournit | À qui | Quand |
|---|---|---|
| Mesure de l'immobilité : `zombie-immobile?` et `ticks-sans-bouger` (dans `zombies-own`), **fournis par la partie C** | Soumia (`zombie-bloque?` peut s'appuyer dessus), Amandine (indicateur de balayage) | disponible ; définition à confirmer avec Soumia |
| Première version du contournement : **Soumia** | Amandine (balayages avec obstacles) | milieu d'itération ; Amandine peut commencer avec le mouvement actuel et relancer ensuite |
| Définition de « immobile » et seuils | Soumia et Vanessa ensemble | première réunion |
| Curseur éventuel pour la vitesse | Amandine (demande) et Soumia (propriétaire de `it2_A`) | avant qu'Amandine ne relance ses balayages |

Fichiers partagés : le fichier principal (variables, curseurs, boutons) et `it1_C_indicateurs_verification.nls` (invariants, modifié par Vanessa). Toute modification est annoncée aux deux autres avant le commit.

## Critères de fin (rappel de `PLAN_ITERATIONS.md`)
- Aucun zombie sur un obstacle ni hors de la carte.
- Moins de 5 % de zombies immobiles.
- 20 graines du modèle complet sans erreur.
- Vitesse, portée et durée de vie des zombies fixées et justifiées.

**Non-régression** :
- `tester-it1` (aucun zombie) doit redonner exactement les 20 lignes de `results/reference_tester_it1.txt` : le code de l'itération 3 ne doit rien changer quand il n'y a pas de zombie. `tester-it3` le vérifie automatiquement (critère 4).
- `tester-it2` (sans obstacle) doit rester vrai sur ses critères. Ses lignes peuvent changer légèrement si la gestion des bords évolue.

## Calendrier proposé
Le plan prévoyait l'itération 3 du 27 novembre au 4 décembre. Les itérations 1 et 2 sont terminées en avance : proposition pour gagner une marge avant l'itération 4 (groupes) :

| Date | Étape |
|---|---|
| à fixer | réunion de lancement (validation, définition de « immobile », conventions) |
| +2 jours | Soumia livre `zombie-bloque?` et `ticks-immobile` |
| +5 jours | point d'étape rapide (15 minutes) : mouvement, premiers balayages, invariants |
| +6 à +7 jours | relecture croisée |
| +8 jours | séance d'assemblage (checklist de `PLAN_ITERATIONS.md`), bilan, tag `it3` |

Si vous préférez rester sur le calendrier du plan, l'assemblage est le 4 décembre.

## Méthode de travail
- Chacune travaille dans **son fichier** : les conflits sont alors rares. Branche commune : `iteration3`.
- Avant de pousser : `git pull --rebase origin iteration3`. Un commit par fonctionnalité terminée, message en français qui dit ce qui est mesuré.
- Jamais de `push --force` sans accord des trois.
- Chaque fonctionnalité est testée (au minimum compilation et `tester-it1` inchangé) avant le push.

## Pièges connus (appris aux itérations 1 et 2)
1. Une déclaration `globals` dans un fichier `.nls` doit précéder toute procédure.
2. `clear-all` (donc `setup`) remet toutes les variables globales à 0 : un test qui appelle `setup` doit sauvegarder et restaurer son état (voir `it1_C`).
3. Les reporters qui utilisent `of` consomment du hasard : les numéros de graines ne sont pas comparables d'une expérience à l'autre.
4. En ligne de commande, une erreur d'exécution dans `go` peut arrêter une expérience BehaviorSpace sans message : tester avec `carefully [ ... ] [ print error-message ]`.
5. Un bouton « forever » s'arrête avec `stop` au niveau de la procédure du bouton ; `die` interrompt la procédure de l'agent concerné.
6. Un agent mort ne peut plus servir d'argument (`member?`, `ask`) : le retrouver par son numéro `who`.
7. `list` avec plus de deux arguments demande des parenthèses : `(list a b c)`.
8. Les curseurs que seul `setup` lit (`nb-zombies`, `nb-obstacles`) doivent être remis à leur valeur après un test.
9. Un humain qui disparaît passe toujours par `mourir [ cause ]` ou `transformer`, jamais par un `die` direct : ces procédures rendent le stock qu'il avait réservé (`liberer-reservation`) et tiennent les compteurs. Sinon, l'invariant des réservations échoue.
10. Chaque test et chaque expérience fixe sa graine (`random-seed`) : sans cela, deux lancements ne donnent pas les mêmes chiffres.
11. 20 graines ne suffisent pas pour départager deux valeurs proches d'un paramètre : compter au moins 100 simulations par valeur.
12. Une mesure appelée à chaque tick dans `go` ne doit consommer aucun tirage aléatoire (pas de `ask zombies`, pas de `of` sur un ensemble : `foreach sort` puis `ask` sur un seul agent), sinon les tests des itérations précédentes changent.
13. Les zombies ne voient que les humains en sortie (`proies-visibles`, `it2_A`) : toute nouvelle règle de détection passe par ce reporter.

## À trancher en début d'itération
- Définition de « zombie immobile » : implémentée par la partie C (moins d'un patch d'un même point pendant 24 ticks, sans proie au contact), à confirmer avec Soumia.
- Vitesse des zombies : curseur ou valeur fixe.
- Garder ou non le calendrier avancé.
- Adopter ou non la relecture croisée.
- Âge initial des zombies (partie B) : tous à 0 aujourd'hui, d'où la disparition groupée au jour 20.

## Message à envoyer
```
Itération 3 (zombies et obstacles). Chacune garde sa lettre :
- Soumia : partie A (déplacement des zombies autour des obstacles)
- Amandine : partie B (paramètres des zombies, balayages)
- Vanessa : partie C (indicateurs spatiaux, invariants, test)
La partie C est faite : tester-it3, indicateurs d'immobilité (zombie-immobile?), invariants, carte de densité. Soumia, zombie-bloque? peut s'appuyer sur zombie-immobile?.
Proposition : une relecture croisée avant l'assemblage (Amandine relit A, Vanessa relit B, Soumia relit C) pour que chacune comprenne tout le modèle.
Détails, dépendances et calendrier dans REPARTITION_IT3.md (branche iteration3).
Pour récupérer la branche : git fetch origin puis git checkout iteration3.
```

## Relecture (Vanessa, 2 décembre 2026)

Tests relancés sans interface sur `iteration3` : `tester-it1` (identique à la référence), `tester-it2` et `tester-it3` vrais. Avec le contournement de Soumia, aucun zombie immobile au pire instant (5 % avant), aucun zombie sur un obstacle.

**Remesure de la partie 3B (Vanessa, 2 décembre 2026, pour Amandine).** Les tables de `BILAN_IT3_B.md` datent d'avant le nouveau déplacement de Soumia : les vitesses du 29 novembre, la portée et la durée de vie reprises de `results/validation_reglages.csv` (ancien déplacement). Tout est remesuré sur le modèle actuel de `iteration4` (contournement de 3A, règle des vivres à laisser), avec la méthode d'Amandine : un paramètre à la fois, 100 graines (1 à 100), stratégie individuelle, 100 humains, 20 zombies, 4 colonies, 30 obstacles, 720 ticks, invariants vérifiés à chaque tick. Résultats : `results/it3_B_remesure.csv`.

| Paramètre | Valeur | Humains vivants à 720 ticks (± IC 95 %) | Bilan d'Amandine | Simulations avec zombies | Bilan d'Amandine |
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

- Invariants vrais partout ; aucune extinction humaine.
- **Les conclusions d'Amandine tiennent** : seule la durée de vie de 240 ticks échoue au critère de persistance (zombies dans au moins 50 % des simulations) ; vitesse 0,5, portée 3 et durée 480 restent un bon choix. Les écarts avec son bilan restent dans l'intervalle de confiance (au plus 1,7 humain).
- **Immobilité : 0 % partout**, en moyenne comme au pire instant, et aucun épisode, aux trois vitesses (avant le contournement : jusqu'à 100 % au pire instant à 0,25, épisodes dans 54 simulations sur 100). La question « seuil moyen ou maximal » de son bilan ne se pose plus avec le nouveau déplacement.
- La ligne de référence (0,5 / 3 / 480) est identique, graine par graine, à la stratégie individuelle de `it4-comparaison`.

- [x] Amandine : reprendre ces chiffres dans `BILAN_IT3_B.md` (tableaux « Comparaison » et « Immobilité »).

**Autres remarques.**
- [x] Les trois expériences `it3-vitesse-*` sont identiques : la vitesse se change à la main dans `vitesse-zombie`. Pour qu'elles se relancent telles quelles, il faudrait un curseur ou une variable globale. **Fait (Amandine)** : variable globale `reglage-vitesse-zombie`, mise à 0,5 par `setup` et changée après `setup` par chaque expérience ; sorties des tests inchangées.
- [x] `results/it3_immobilite_vitesse_05.csv` fait 11,5 Mo (une ligne par tick) : à remplacer par un résumé ou à ne plus versionner. **Fait (Amandine)** : les trois tables tick par tick (17 Mo) sont retirées ; résumé dans `results/it3_immobilite_avant_contournement.csv` ; les expériences `it3-vitesse-*` donnent la moyenne et le maximum d'immobilité par simulation. L'expérience `it3-immobilite-vitesse-05` est supprimée.
