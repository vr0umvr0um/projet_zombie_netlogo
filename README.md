# Colonies et zombies : projet NetLogo (SMASE)

Simulation multi-agents d'une infection zombie dans plusieurs colonies. Les humains vivent en colonies, sortent chercher de la nourriture et sont exposés aux zombies. Le modèle n'est pas calibré sur des données réelles : l'itération 5 (sensibilité, données Covid-19, calibration, validation) a été abandonnée.

**Question :** quelle stratégie de ravitaillement (individuelle, groupe fixe, groupe adaptatif) influence la proportion de survivants après 30 jours (720 ticks) ?

Cadre proie-prédateur : la nourriture joue le rôle de l'herbe, les humains celui des proies, les zombies celui des prédateurs.

Ce README explique comment utiliser le dépôt. Le raisonnement scientifique (question, modèle, vérification, limites) est à rédiger par l'équipe dans le rapport et l'onglet Info du modèle.

## État d'avancement

| Itération | Contenu | État |
|---|---|---|
| 1 | environnement / humain (colonies, nourriture, sorties individuelles, reproduction) | terminée : critères 1 à 6 vérifiés |
| 2 | humain / zombie (attaque, défense, infection, transformation) | terminée : critères 1 à 4 vérifiés, courbes tracées |
| 3 | environnement / zombie (obstacles et bords) | parties A, B et C écrites, `tester-it3` vrai ; paramètres de B remesurés sur le modèle final (`results/it3_B_zombies_eternels.csv`) |
| 4 | stratégies de groupe (groupe fixe, groupe adaptatif) | parties A, B et C écrites, `tester-it4` vrai (critères 1 à 4) ; famine du groupe fixe expliquée et corrigée (vivres à laisser) |
| 5 | sensibilité, données Covid-19, calibration, validation | abandonnée |

**Zombies éternels (11 décembre 2026, fusionnés dans `main` le 14 décembre)** : la durée de vie des zombies est retirée (curseurs `duree-vie-zombie` et `gain-attaque-zombie`, compteur `nb-zombies-vieux`, `zombie-se-nourrir`). Un zombie ne disparaît plus que détruit par une défense réussie. Le même jour : les zombies ignorent les infectés, l'appel à la horde (Amandine), la vitesse 1,25, les visuels, le placement espacé et l'attraction par le bruit (Soumia) ont été intégrés. `tester-it1` à `tester-it4` restent vrais (référence de `tester-it1` régénérée pour les nouvelles cartes) ; `it2-calibration-defense`, la partie 3B, les courbes des itérations 2 et 3, la carte de densité, la comparaison des stratégies et le rayon de repérage ont été remesurés sur ce modèle, ainsi que la validation des réglages (`results/validation_reglages.csv`, invariants vrais dans toutes les simulations), et toutes les figures régénérées. Soumia a validé le 14 décembre la priorité de la horde sur le bruit, le retrait de l'extension `sound` (seul `audio-local` joue les tirs) et le repli du placement des colonies : sans case libre à plus de 3,2 patches d'un rocher, la colonie se place sans cette marge.

## Prérequis

- NetLogo 7.0.4.
- L'extension `audio-local` (dossier `audio-local/` du dépôt, trouvée par NetLogo à côté du modèle).
- Python 3 pour les figures, dans un environnement virtuel (`.venv/`, ignoré par git) :

  ```powershell
  python -m venv .venv
  .venv\Scripts\python -m pip install -r requirements.txt
  ```

## Lancer le modèle

1. Ouvrir `Projet_zombies_base.nlogox` dans NetLogo (les fichiers `.nls` doivent rester dans le même dossier).
2. Cliquer sur « Initialisation » (`setup`), puis sur « Simulation » (`go-visuel` : `go` plus le son des tirs) : la simulation s'arrête à 720 ticks (30 jours, 1 tick = 1 heure).
3. Le curseur de vitesse de NetLogo, en haut de la fenêtre, règle la vitesse d'affichage. Le moniteur « Temps simulé » indique le jour et l'heure.
4. Les autres curseurs règlent les paramètres ; le sélecteur `strategie` choisit la stratégie de ravitaillement.

Lecture de la carte : les humains présents à la colonie sont cachés et comptés dans l'étiquette de la maison (« 25 h (2 inf.) / 72 » : habitants, présents et en sortie, infectés, stock) ; la somme des étiquettes est donc égale au moniteur « Humains vivants ». Seuls les humains en sortie sont visibles (bleu ciel, orange s'ils sont infectés). Les zombies sont verts, rouges quand ils rejoignent une alerte de horde, et de la même taille que les humains. La maison est bleue si son stock atteint `s-min`, bleu foncé en dessous, noire à zéro et grise sans habitant ; la caisse d'un point de ravitaillement est verte si son stock atteint la moitié du maximum, orange en dessous et grise à zéro.

La colonie protège ses habitants : un zombie ne voit, ne poursuit et n'attaque que les humains en sortie (TP5 : l'humain se défend « pendant le déplacement »). Un infecté qui rentre peut se transformer à la colonie ; le zombie qui apparaît n'attaque ensuite que les humains qui sortent.

Comportement des zombies, par ordre de priorité (`zombie-agir`, `it2_A`) : attaquer un humain au contact, poursuivre un humain visible (rayon `portee-detection`), rejoindre l'alerte de horde, suivre le bruit d'un tir, errer. **Horde** (`zombies_appel_horde.nls`, Amandine) : une attaque alerte les zombies à moins de 5 patches, qui se dirigent vers le lieu de l'attaque pendant 12 ticks (ils passent en rouge). **Bruit** (`attraction_bruit.nls`, Soumia) : une défense réussie (un tir) laisse un bruit d'intensité 6 qui baisse de 1 par tick ; un zombie l'entend si sa distance ne dépasse pas l'intensité restante.

Réglages par défaut retenus :

| Paramètre | Valeur | Paramètre | Valeur |
|---|---|---|---|
| `nb-humains` / `nb-zombies` / `nb-colonies` | 100 / 20 / 4 | `capacite-transport` | 50 |
| `nb-points-ravitaillement` | 16 | `consommation-jour` | 0,25 |
| `stock-initial-point` | 150 | `s-min` | 80 |
| `regeneration-point` | 0,5 | `seuil-naissance` / `taux-naissance` | 80 / 0,01 |
| `proba-defense` | 0,125 | `proba-infection` | 0,5 |
| `proba-mort-attaque` | 0,1 | `portee-detection` | 3 |
| vitesse des zombies (`reglage-vitesse-zombie`) | 1,25 patch par tick | attraction par le bruit | activée par `setup` |

## Organisation du code

Un fichier par partie (A, B, C) et par itération, inclus dans le fichier principal.

| Fichier | Rôle |
|---|---|
| `Projet_zombies_base.nlogox` | interface, variables communes, `setup`, `go`, expériences BehaviorSpace |
| `it1_A_environnement_colonies.nls` | carte, points de ravitaillement, colonies, consommation, famine, naissances, mort |
| `it1_B_humains_sorties.nls` | humains, sorties individuelles de ravitaillement |
| `it1_C_indicateurs_verification.nls` | indicateurs, invariants, `tester-it1` |
| `it2_A_zombies.nls` | création et comportement des zombies |
| `it2_B_infection_defense.nls` | défense, infection, transformation (côté humain) |
| `it2_C_indicateurs_tests.nls` | indicateurs d'infection, scénarios unitaires, `tester-it2` |
| `it3_A_zombies_obstacles.nls` | contournement des obstacles et des bords par les zombies, dégagement d'un zombie bloqué |
| `it3_B_zombies_parametres.nls` | vitesse et portée des zombies retenues (chiffres : `results/it3_B_zombies_eternels.csv`) |
| `it3_C_indicateurs_tests.nls` | zombies immobiles et sur obstacle, invariants des zombies, carte de densité, `tester-it3` |
| `it4_A_groupe_fixe.nls` | groupe fixe : formation, trajet, collecte et retour communs ; groupe réduit à ce que la colonie peut nourrir (`TESTS_IT4_A.md`) |
| `it4_B_groupe_adaptatif.nls` | groupe adaptatif : 1 + zombies repérés autour de la colonie, plafonné par `taille-groupe` |
| `it4_C_comparaison_tests.nls` | défense collective, plafond de sorties, indicateurs de comparaison, invariants des groupes, `tester-it4` |
| `zombies_appel_horde.nls` | appel à la horde (Amandine) |
| `attraction_bruit.nls` | bruit des tirs et attraction des zombies (Soumia) |
| `visuels_modele.nls` | formes, étiquettes et dessin de la carte (Soumia) |
| `audio-local/`, `sons/` | extension NetLogo (source Java et jar) pour le son et les étiquettes ; son du tir |
| `tests/` | tests en ligne de commande (`it2_A_zombies.xml` : zombies éternels, poursuite, défense, infectés non repérés) |
| `analyse/` | scripts Python d'analyse |
| `results/` | CSV produits par BehaviorSpace |
| `figures/` | figures produites par les scripts |

Les variables communes (`globals`, `*-own`) sont dans le fichier principal : toute modification doit être annoncée à l'équipe.

## Tests et expériences

- **Boutons « Test it1 » à « Test it4 »** (procédures `tester-it1-pas` à `tester-it4-pas`) : lancent 20 graines et affichent les critères de sortie dans le Centre de commandes (comptez quelques minutes chacun). Ce sont des boutons « forever » : **recliquer dessus arrête le test**, le relancer le reprend, et « setup » l'annule. Le moniteur « Test en cours » indique la graine et le jour. Les procédures `tester-it1` et `tester-it2` font la même chose d'un seul bloc, sans interruption possible : elles servent à la ligne de commande.
- **`invariants-ok?`** : vrai si les stocks sont positifs, les états valides, les humains et les zombies conservés, et aucune infection n'apparaît sans zombie. `liste-invariants-violes` dit lequel échoue.
- **Expériences BehaviorSpace** : `it1-stabilite`, `it1-reglage-taux-naissance`, `it2-courbes`, `it2-calibration-defense` (`proba-defense` de 0 à 0,5, sans obstacle et avec 30 obstacles, 100 graines par valeur ; analyse : `python analyse/calibration_defense.py`, figure `figures/it2_calibration_defense.png`).
- **Validation des réglages** : `python analyse/validation_reglages.py --lancer` balaie chaque curseur seul autour de sa valeur par défaut (100 graines par valeur, modèle complet et sans zombie, invariants vérifiés à chaque tick), puis écrit la synthèse dans `results/validation_reglages.csv`. Sans `--lancer`, il refait seulement la synthèse à partir des tables de `results/validation_reglages/` (non versionnées).
- **Non-régression** : sans zombie, `tester-it1` doit redonner exactement les 20 lignes de `results/reference_tester_it1.txt` ; `tester-it3` le vérifie automatiquement.
- **Itération 4** : expérience `it4-comparaison` (3 stratégies × 100 graines), puis `python analyse/comparaison_strategies_it4.py` (figure `figures/it4_comparaison.png`). Les tests des itérations 1 à 3 remettent `strategie` sur « individuelle ».
- **Itération 3** : expériences `it3-courbes` et `it3-densite`, puis `python analyse/carte_densite_it3.py` (figures `figures/it3_courbes.png` et `figures/it3_carte_densite.png`).
- **Paramètres des zombies (3B)** : expériences `it3-vitesse-025`, `it3-vitesse-05` et `it3-vitesse-075` (100 graines chacune, immobilité moyenne et maximale par simulation). La vitesse est la variable globale `reglage-vitesse-zombie`, mise à 1,25 par `setup` : chaque expérience la change après `setup`, sans modifier le code. Remesure du 11 décembre sur le modèle complet (100 graines par valeur, stratégie individuelle, 30 obstacles, portées mesurées à la vitesse 1,25 ; `results/it3_B_zombies_eternels.csv`) :

  | Vitesse | 0,25 | 0,5 | 0,75 | **1,25** |
  |---|---:|---:|---:|---:|
  | Humains à 720 ticks (± IC 95 %) | 92,1 ± 1,0 | 90,4 ± 0,9 | 88,8 ± 1,1 | **85,0 ± 1,0** |
  | Zombies à 720 ticks | 22,5 | 22,9 | 23,8 | 24,2 |

  | Portée | 2 | **3** | 5 |
  |---|---:|---:|---:|
  | Humains à 720 ticks (± IC 95 %) | 88,2 ± 1,1 | **85,0 ± 1,0** | 81,7 ± 1,2 |
  | Zombies à 720 ticks | 23,4 | 24,2 | 25,4 |

  Invariants vrais, aucune extinction, aucun zombie immobile ; il reste des zombies dans toutes les simulations. La vitesse a le plus d'effet (7 humains d'écart entre 0,25 et 1,25), la portée 6,5 entre 2 et 5. Choix de 1,25 (Amandine) : un humain avance d'1 patch par tick en ligne droite (`neighbors4`), donc le zombie est plus rapide dans toutes les directions et la poursuite a un sens ; un zombie alerté à 5 patches rejoint la horde en 4 ticks, avant la fin de l'alerte (10 ticks à 0,5, jamais à 0,25) ; le modèle reste viable. 1,25 est la seule valeur testée au-dessus de 1 : ce n'est pas un optimum.
- **Rayon de repérage du groupe adaptatif (4B)** : expérience `it4-B-rayon` (rayons 0, 1, 2, 3, 5, 8 et 12, graines 1 à 100 pour chacun, 700 simulations). Le rayon est la variable globale `reglage-rayon-reperage`, égale à `portee-detection` après `setup`.
- **Reproductibilité** : chaque test et chaque expérience fixe sa graine. `tester-it1` et les simulations de `tester-it2` utilisent les graines 1 à 20, les scénarios d'attaque et d'infection de `tester-it2` repartent de `graine-scenarios` (1), et les expériences BehaviorSpace utilisent le numéro de simulation (`random-seed behaviorspace-run-number`). Deux lancements donnent exactement la même sortie.

Lancer une expérience sans interface sous Windows (exemple pour `it2-courbes`, depuis ce dossier) :

```bash
"C:/Program Files/NetLogo 7.0.4/runtime/bin/java" -cp "C:/Program Files/NetLogo 7.0.4/app/*" org.nlogo.headless.Main --model Projet_zombies_base.nlogox --experiment it2-courbes --threads 8 --table results/it2_courbes.csv
```

Un test du dossier `tests/` se lance de la même façon avec `--setup-file tests/it2_A_zombies.xml --experiment s`. Attention : en ligne de commande, une erreur NetLogo arrête le test sans message et la commande se termine quand même avec le code 0. Un test n'est réussi que si toutes ses lignes « : true » sont affichées.

## Refaire les courbes et figures

Toutes les figures de `figures/` ont été régénérées le 11 décembre 2026 sur le modèle final. Pour les refaire, lancer les expériences sans interface (commande ci-dessus, avec `--threads` selon la machine), puis les scripts avec le Python du `.venv` :

| Expérience | Table | Script | Produit |
|---|---|---|---|
| `it2-courbes` | `results/it2_courbes.csv` | `analyse/courbes_it2.py` | `figures/it2_courbes.png` |
| `it2-calibration-defense` | `results/it2_calibration_defense.csv` | `analyse/calibration_defense.py` | `figures/it2_calibration_defense.png` |
| `it3-courbes`, `it3-densite` | `results/it3_courbes.csv`, `results/it3_densite.csv` | `analyse/carte_densite_it3.py` | `figures/it3_courbes.png`, `figures/it3_carte_densite.png` |
| `it4-comparaison` | `results/it4_comparaison.csv` | `analyse/comparaison_strategies_it4.py` | `figures/it4_comparaison.png` |
| `it4-B-rayon` | `results/it4_B_rayon.csv` | `analyse/rayon_reperage_it4.py` | `results/it4_B_rayon_synthese.csv` |

Résultats sur le modèle final (100 graines par stratégie, 20 zombies, 30 obstacles, invariants vrais dans toutes les simulations) :

| Stratégie | Survivants à 720 ticks (± IC 95 %) | Retours qui ramènent un infecté | Nourriture nette par humain parti |
|---|---:|---:|---:|
| individuelle | 85,0 % ± 1,0 | 67 % | 35,2 |
| groupe fixe | **90,7 % ± 1,8** | 15 % | 15,2 |
| groupe adaptatif | 86,2 % ± 1,4 | 55 % | 33,9 |

Le groupe fixe garde 5,7 points de survivants de plus que la stratégie individuelle (IC 95 % de l'écart : ± 1,8), le groupe adaptatif 1,3 point (± 1,2). Le groupe fixe protège mieux (peu de retours infectés) mais rapporte moins de nourriture par sortie et connaît un peu plus de famine (0,47 mort contre 0,15). Pour le groupe adaptatif, les survivants montent avec le rayon de repérage : 85,0 % à 0, 86,3 % à 3 (`portee-detection`), 91,2 % à 12.

Autres chiffres : 84,9 humains et 25,8 zombies au jour 30 sans obstacle (`it2-courbes`, 20 graines) ; avec 30 obstacles, 85,8 humains et 23,8 zombies, aucun passage sur un obstacle et aucun zombie immobile (`it3-courbes`). Les zombies passent 22,8 % de leur temps sur le bord de la carte, qui ne fait que 11,8 % de la surface.

## Limites connues

- Pas de données réelles : l'itération 5 (sensibilité, données Covid-19, calibration, validation) a été abandonnée. Les paramètres sont fixés par des balayages et des critères de plausibilité, pas par une calibration.
- Les zombies ne repèrent pas les humains infectés (`proies-visibles`, `it2_A`) : ils ne les poursuivent ni ne les attaquent, donc un infecté ne peut plus être tué par un zombie ni le détruire en se défendant. Il rentre et se transforme ou meurt à la colonie.
- Les zombies sont éternels : ils ne meurent ni de vieillesse ni de faim, et seule une défense réussie les détruit. C'est l'hypothèse du TP5 « le zombie n'a pas besoin de nourriture ». Une attaque peut tuer l'humain (`proba-mort-attaque`) sans nourrir le zombie : le couplage proie-prédateur ne passe plus que par les transformations et les défenses. 
- Le TP5 dit que l'humain choisit « le point le plus proche dont le stock est strictement positif » ; le modèle choisit le plus proche **rentable** (correction de l'itération 1), pour qu'aucune sortie ne coûte plus qu'elle ne rapporte. Écart à justifier dans le rapport.
- Un critère de l'itération 1 est évalué statistiquement (au moins 18 simulations sur 20). Depuis la réservation du stock, aucune des 20 graines ne connaît plus de famine : celle de la graine 8, attribuée à la malchance, venait d'un point vidé par une autre colonie.
- `proba-defense` (0,125) : le critère de calibrage (zombies présents à 720 ticks dans au moins 50 % des simulations, humains éteints dans au plus 10 %) est rempli pour toutes les valeurs de 0 à 0,5 et ne départage plus. Sur le modèle complet du 11 décembre (zombies éternels qui ignorent les infectés, horde, vitesse 1,25, placement espacé, attraction par le bruit ; 100 graines par valeur), il reste des zombies dans au moins 99 % des simulations pour toutes les valeurs, et aucune simulation ne perd tous ses humains. À 0,125 : 24 zombies et 85 à 86 humains à 720 ticks, contre 2,9 zombies et 88 à 89 humains avant ces changements. Le nombre de zombies au jour 30 baisse régulièrement avec la défense (30 à 0, 9 à 11 à 0,5), les humains montent de 83 à 94. Les zombies finissent autour de leur effectif initial (20) vers 0,2 à 0,225, avec ou sans obstacle : en dessous, les infections créent plus de zombies que les défenses n'en détruisent ; au-dessus, ils reculent. À 0,125, les zombies passent de 20 à 24 et plus de 80 % des simulations finissent avec plus de zombies qu'au départ (86 % sans obstacle, 82 % avec 30). Le choix de 0,125, sous ce seuil, reste à valider en équipe ; la comparaison des stratégies n'a pas été refaite à d'autres valeurs. Figure : `figures/it2_calibration_defense.png`.
- **Vivres à laisser** (`vivres-a-laisser`, `it1_B`) : un départ, seul ou en groupe, doit laisser à la colonie une journée de consommation pour ceux qui restent. Sans cette règle, un groupe de 5 pouvait vider le stock et ceux restés à la colonie mouraient tous au repas suivant. La comparaison des stratégies en dépend directement : règle à justifier dans le rapport.


## Visuels et son (Soumia)

Les personnages, colonies, rochers et réserves ont leurs propres formes, la carte est plus grande à l'écran et les étiquettes restent dans le cadre. Le nombre de cases du monde ne change pas. Le placement aléatoire des éléments fixes réserve de l'espace entre les dessins : les cartes diffèrent de celles d'avant le 11 décembre, d'où la référence de `tester-it1` régénérée.

L'extension `audio-local` (source `audio-local/AudioLocal.java`) dessine les étiquettes et joue le son du tir avec le Java fourni avec NetLogo (`javax.sound.sampled`), donc sans lecteur propre à un système (Windows, macOS, Linux). Sans sortie audio, la lecture échoue sans arrêter la simulation et le son est coupé. Le son n'est joué que par le bouton « Simulation » (`go-visuel`), jamais par les tests ni les expériences, qui appellent `go`. Quitter complètement NetLogo avant de rouvrir le modèle après une mise à jour de l'extension.
