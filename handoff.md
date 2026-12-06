# Transfert — projet zombies NetLogo (TP5)

État au 6 décembre 2026.

## 1. Objectif du projet

- Modèle NetLogo 7.0.4 (`Projet_zombies_base.nlogox` et fichiers `.nls` par itération et par partie) : des colonies d'humains font des sorties de ravitaillement face à des zombies.
- But : comparer les stratégies de sortie (individuelle, groupe fixe, groupe adaptatif), puis calibrer et valider le modèle (itération 5).
- Équipe : Soumia (partie A), Amandine (partie B), Vanessa (partie C, utilisatrice, compte git `vr0umvr0um`).

## 2. Décisions prises

- **Colonie protégée** : seuls les humains en sortie peuvent être vus et attaqués (`proies-visibles`). Sinon, les zombies vident les colonies et les stratégies de sortie ne comptent plus.
- **Défense collective** : `1 - (1 - p)^k` pour k membres. Chaque membre se défend de façon indépendante.
- **Plafond de sorties** : un groupe compte pour une sortie, pour comparer les stratégies à nombre de départs égal.
- **Réduction du groupe** : on essaie l'effectif voulu, puis un de moins, jusqu'à 2, puis une sortie seule (`decider-sortie-groupe`, `it4_A_groupe_fixe.nls`). Avant, un groupe trop cher pour la colonie attendait, et la colonie mourait de faim.
- **Vivres à laisser** : tout départ, seul ou en groupe, laisse à la colonie une journée de consommation pour ceux qui restent (`vivres-a-laisser`, `it1_B_humains_sorties.nls`).
  - Cause mesurée : 100 % des morts de famine du groupe fixe arrivaient pendant qu'un groupe de la colonie était dehors. Un groupe de 5 prenait environ 50 unités d'un coup.
  - Effet secondaire assumé : la stratégie individuelle change sur 4 graines sur 100 (88,15 → 88,02 % de survivants).
- **Paramètres des zombies (3B)** : vitesse 0,5, portée 3, durée de vie 480. Remesurés sur 100 graines (`results/it3_B_remesure.csv`). L'immobilité est à 0 % avec le contournement de 3A.
- **Reproductibilité** : graine `(((behaviorspace-run-number - 1) mod 100) + 1)`. Les mesures prises à chaque tick ne consomment pas de nombres aléatoires (`foreach sort`, jamais `ask` ni `of` sur un ensemble d'agents).
- **Résultats finaux** (100 graines, taille 5, 20 zombies, 30 obstacles) :

  | Stratégie | Survivants | Écart à l'individuelle |
  |---|---:|---:|
  | Individuelle | 88,0 % | — |
  | Groupe fixe | 96,6 % | +8,6 ± 1,6 points |
  | Groupe adaptatif (rayon 3) | 92,2 % | +4,2 ± 1,9 points |

## 3. Contraintes et règles

- Vanessa ne modifie que la partie C des itérations 3 et 4, sauf accord explicite. Accords déjà donnés : réduction du groupe, vivres à laisser.
- Jamais de `push --force` sans l'accord des trois.
- Commit et push seulement sur demande.
- Ne pas fusionner une PR soi-même : c'est une décision d'équipe.
- Rôles pour les corrections : Vanessa corrige et harmonise ; Soumia et Amandine vérifient.
- Ne pas partager l'adresse e-mail de l'utilisatrice.
- L'outil de contrôle de l'ordinateur refuse d'ouvrir les fichiers des dossiers `.claude` : demander à l'utilisatrice d'ouvrir le modèle elle-même.

## 4. État actuel

- **Itérations 1 à 4 terminées** : PR #1 (`iteration4` → `main`) fusionnée le 6 décembre 2026, commit `af5fccf`.
- **Historique réécrit, fait hors de cette session** (branche `claude/remove-claude-presence-7914d7`) :
  - les commits ont de nouveaux identifiants, par exemple `iteration4` passe de `f71aebf` à `5956887` ;
  - les lignes `Co-Authored-By: Claude` ont disparu ;
  - `gh pr view 1` ne trouve plus la PR.

  Les identifiants de commit cités dans les anciennes docs ou conversations ne sont plus valides.
- **Tests** : `tester-it1` à `tester-it4` sont tous vrais, sans interface et dans l'interface de NetLogo (boutons Test it1 à it4). Les cas ciblés passent : `tests/it4_A_cas_groupes.xml` et `tests/it4_A_validation_soumia.xml`.
- **Tests sans interface** : utiliser une copie du modèle avec l'expérience injectée (script `run.sh` de l'ancienne session, dans un dossier temporaire peut-être effacé). `--setup-file` ne marche pas en 7.0.4.
- **Piège** : une erreur dans le `setup` d'une expérience BehaviorSpace lancée sans interface n'affiche rien. Toujours vérifier que la dernière ligne attendue s'affiche.
- **Branches locales** :
  - les branches `claude/validation-groupe-budget-56904b`, `claude/amandine-it3-cleanup-b0afd0` et `claude/project-branches-analysis-0e24cd` sont supprimées ;
  - `iteration3` et `correction-iteration1-iteration2` restent, alors qu'elles sont maintenant dans `main`.
- **Non versionné** : `figures/it4_comparaison.png`, `handoff.md`.

## 5. Approches abandonnées

- **Groupe qui attend d'avoir le budget complet** : il provoquait la famine (39 simulations sur 100 avec au moins 20 morts de faim). Remplacé par la réduction du groupe.
- **Hypothèse « le partage du point de ravitaillement cause la famine »** : rejetée par la mesure, le revenu total ne change pas. La cause était la réserve vidée au départ.
- **Lancer NetLogo depuis bash** : erreur d'analytics interne et interface vide. Utiliser l'ouverture normale de l'application.
- **Option `--setup-file` en mode sans interface** : ne fonctionne pas en NetLogo 7.0.4.

## 6. Questions ouvertes

- **Rayon de repérage du groupe adaptatif** : 3 (par défaut, `portee-detection`) ou 8 (97,4 % de survivants, devant le groupe fixe) ? Le code garde 3. La conclusion de la comparaison en dépend (`BILAN_IT4_B.md`).
- **Qui a réécrit l'historique et pourquoi la PR #1 est introuvable** sur GitHub ? À vérifier avec l'équipe avant tout push, car les copies locales de Soumia et d'Amandine ont l'ancien historique.
- Supprimer `iteration3` et `correction-iteration1-iteration2` (en local et sur GitHub) ?
- Versionner `figures/it4_comparaison.png` ?
- **Taille de groupe à retenir** : 2, 3 ou 5, à remesurer avec la règle des vivres à laisser.
- **Plafond de sorties** : faut-il tester plus d'une sortie simultanée par colonie ?

## 7. Prochaine étape

- Synchroniser et vérifier que `main` contient bien tout :

  ```powershell
  git fetch origin; git switch main; git pull --ff-only; git log --oneline -3
  ```

  Attendu : `af5fccf Merge pull request #1 from vr0umvr0um/iteration4` en tête.
- Puis, avec l'équipe : trancher le rayon (3 ou 8) et lancer l'itération 5.
  - Sur une nouvelle branche `iteration5` depuis `main`.
  - D'abord : intégrer les données Covid-19 et calibrer l'infection.
  - Ensuite : sensibilité de la taille du groupe et du plafond de sorties.
  - Enfin : onglet Info et rapport, avec la justification des choix de la section 2 (vivres à laisser, rayon, colonie protégée, point le plus proche *rentable*, repas du zombie).
