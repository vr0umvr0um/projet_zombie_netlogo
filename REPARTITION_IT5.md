# Répartition de l'itération 5 (expériences, calibration, validation)

**Branche** : `iteration5`, créée le 6 décembre 2026 à partir de `iteration4`, c'est-à-dire `main` (itérations 1 à 4 fusionnées) plus la ligne `handoff.md` du `.gitignore`.

**Dates prévues** : du 9 au 14 décembre, puis répétition de l'oral du 14 au 16 décembre (`PLAN_ITERATIONS.md`).

**État** :
- partie C : squelette d'analyse écrit et testé ;
- parties A et B : pas commencées.

## Qui fait quoi (repris de `PLAN_ITERATIONS.md`)

| Personne | Partie | Contenu |
|---|---|---|
| Soumia | **A** | BehaviorSpace : sensibilité, un paramètre à la fois, puis plan principal (3 × 2 × 2 × 20 = 240 simulations) |
| Amandine | **B** | Données Covid (France, Santé publique France / data.gouv.fr) : préparation (`01_preparation.py`), grille de calibration sur 2 paramètres |
| Vanessa | **C** | Analyse Python (moyenne et dispersion), validation sur la seconde période, README et description ODD |

**Critères de sortie** :
- résultats reproductibles : graines notées, README ;
- figures lisibles ;
- seuil de RMSE fixé **avant** la calibration ;
- validation sans réajustement ;
- limites rédigées.

## Correspondance avec les données (TP5)

| Covid-19 | Modèle | Compteur cumulé |
|---|---|---|
| Nouveaux cas | Nouveaux humains infectés | `nb-nouvelles-infections` |
| Décès | Morts dues à l'infection seulement | `nb-morts-infection` |

1 tick = 1 heure, donc une période de 30 jours = 720 ticks.

## Partie C (squelette, Vanessa)

`analyse/validation_it5.py` :
- **Lecture** : une table BehaviorSpace mesurée **à chaque tick**. Les colonnes de paramètres qui varient (grille de calibration) sont détectées seules.
- **Séries journalières** : nouveaux cas et décès de chaque jour, par simulation. Ce sont les différences des compteurs cumulés tous les 24 ticks.
- **Résumé** : moyenne, écart-type et intervalle de confiance à 95 %, par jeu de paramètres et par jour.
- **Comparaison** : RMSE entre la série moyenne du modèle et les données d'une période, pour chaque jeu de paramètres. Une figure par série : courbe moyenne, bande des simulations du 10e au 90e centile, données.
- **Verdict** : seulement si le seuil de RMSE est fixé. Sinon, le script affiche « Pas de verdict ».
- **Vérification** : `--demo` compare le modèle à sa propre moyenne et donne une RMSE nulle. Le script a été testé sur 10 simulations (`proba-defense` 0,125 et 0,3, 5 graines chacune) et sur une vague factice.

```powershell
python analyse/validation_it5.py <table du modele> <donnees de la periode> --seuil <RMSE> --figure figures/it5_validation_periode2.png
```

Reste à faire pour C, une fois A et B avancées :
- lancer la validation sur la seconde période avec les paramètres retenus par la calibration ;
- compléter le README (comment rejouer l'itération 5) ;
- rédiger la description ODD.

## Contrats proposés (à confirmer)

- **Avec B (Amandine)**, format des données préparées : un CSV par période, colonnes `jour` (0 à 29), `cas` et `deces` (nouveaux par jour), 30 lignes.
  - Proposition de noms : `donnees/covid_periode1.csv` et `donnees/covid_periode2.csv`.
  - Si la préparation produit un autre format, c'est le script de C qui s'adapte.
- **Avec A (Soumia)** et B, expériences de calibration et de validation :
  - `runMetricsEveryStep="true"`, 720 ticks ;
  - métriques `nb-nouvelles-infections` et `nb-morts-infection` au minimum ;
  - graines notées avec la convention habituelle : `random-seed (((behaviorspace-run-number - 1) mod N) + 1)`.
  - Attention : il faut placer les `enumeratedValueSet` dans `<constants>`, sinon NetLogo 7.0.4 refuse l'expérience.

## À décider en équipe AVANT la calibration

- [ ] **Mise à l'échelle** (`NORMALISATION` dans le script) : le modèle a 100 humains, la France des millions d'habitants.
  - Par défaut, chaque série est ramenée à sa **part cumulée** (cumul du jour / total des 30 jours). On compare alors la forme de l'épidémie, pas son ampleur.
  - Autres choix possibles : par habitant, ou série brute.
- [ ] **Seuil de RMSE** (`SEUIL_RMSE`) : il doit être fixé et noté ici avant de regarder les résultats de la calibration.
- [ ] **Les deux périodes de 30 jours** et les **2 paramètres calibrés** (partie B).

## Point d'attention mesuré (6 décembre 2026)

Sur les 10 simulations de test (stratégie individuelle, réglages par défaut), il y a **5 à 6 infections et 1 à 2 morts par infection en 30 jours** en moyenne. Des cas apparaissent environ 4 jours sur 30 seulement. La colonie protège ses habitants : seuls les humains en sortie sont exposés.

- Une courbe épidémique aussi courte est très bruitée : la RMSE variera surtout d'une graine à l'autre.
- Il faudra probablement plus de graines par jeu de paramètres pour la calibration (au moins 20).
- Choisir des paramètres qui font varier la dynamique infectieuse (par exemple `proba-infection`, `proba-mort-infection`, `delai-transformation` ou `proba-defense`).
- À discuter avec Amandine avant de fixer la grille.
