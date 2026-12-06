"""Iteration 5 (partie C) : analyse des simulations et validation sur la seconde periode.

Squelette : les fonctions de calcul sont ecrites et testees, les choix a faire en equipe sont
marques A DECIDER et le script refuse de conclure tant qu'ils ne sont pas faits.

Correspondance (TP5, section Donnees) :
- cas Covid    <-> nouveaux humains infectes : compteur cumule `nb-nouvelles-infections` ;
- deces Covid  <-> morts dues a l'infection : compteur cumule `nb-morts-infection`.
1 tick = 1 heure, 24 ticks = 1 jour, 720 ticks = 30 jours.

Entrees :
1. Table BehaviorSpace du modele, mesuree a chaque tick (runMetricsEveryStep="true"), avec au moins
   les metriques `nb-nouvelles-infections` et `nb-morts-infection`. Les colonnes de parametres qui
   varient (grille de calibration) sont detectees seules : une combinaison = un jeu de parametres.
2. Donnees Covid d'une periode, preparees par la partie B (contrat propose, a confirmer avec
   Amandine) : CSV avec les colonnes `jour` (0 a 29), `cas` et `deces` (nouveaux par jour).

Usage, depuis la racine du depot :
    python analyse/validation_it5.py <table modele> <donnees periode> [--seuil RMSE] [--figure chemin]

Sans donnees Covid, `--demo` compare le modele a lui-meme (verification du calcul : RMSE nulle).
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
TICKS_PAR_JOUR = 24
NB_JOURS = 30
SERIES = {"cas": "nb-nouvelles-infections", "deces": "nb-morts-infection"}

# A DECIDER en equipe, AVANT la calibration (critere de sortie de l'iteration 5) :
# - la mise a l'echelle : le modele a 100 humains, la France des millions d'habitants. Par defaut,
#   chaque serie est ramenee a sa part cumulee (cumul du jour / total des 30 jours), qui compare la
#   forme de l'epidemie et non son ampleur. Autres choix possibles : par habitant, ou serie brute.
# - le seuil de RMSE en dessous duquel la validation est acceptee.
NORMALISATION = "part_cumulee"
SEUIL_RMSE = None

COLONNES_BEHAVIORSPACE = {"[run number]", "[step]"}


def lire_table(chemin):
    """Lit une table BehaviorSpace (format --table) en sautant l'en-tete de NetLogo."""
    lignes = Path(chemin).read_text(encoding="utf-8").splitlines()
    debut = next(i for i, ligne in enumerate(lignes) if ligne.startswith('"[run number]"'))
    return pd.read_csv(chemin, skiprows=debut)


def parametres_varies(table):
    """Colonnes d'entree qui prennent plusieurs valeurs : elles definissent les jeux de parametres."""
    metriques = set(SERIES.values())
    candidates = [c for c in table.columns if c not in COLONNES_BEHAVIORSPACE and c not in metriques]
    return [c for c in candidates if table[c].nunique() > 1 and not c.startswith(("count ", "nb-", "proportion", "invariants"))]


def series_journalieres(table):
    """Une ligne par simulation et par jour : nouveaux cas et deces du jour (difference des cumuls)."""
    manque = [m for m in SERIES.values() if m not in table.columns]
    if manque:
        sys.exit(f"Metriques absentes de la table : {manque}. L'experience doit les mesurer a chaque tick.")
    if table["[step]"].max() < TICKS_PAR_JOUR * NB_JOURS:
        sys.exit(f"La table s'arrete au tick {table['[step]'].max()} : il faut {TICKS_PAR_JOUR * NB_JOURS} ticks.")
    params = parametres_varies(table)
    bornes = table[table["[step]"] % TICKS_PAR_JOUR == 0]
    resultats = []
    for (run, *_), d in bornes.groupby(["[run number]"] + params, sort=True):
        d = d.sort_values("[step]").set_index("[step]")
        ligne = {"run": run, **{p: d[p].iloc[0] for p in params}}
        for jour in range(NB_JOURS):
            debut, fin = jour * TICKS_PAR_JOUR, (jour + 1) * TICKS_PAR_JOUR
            resultats.append({**ligne, "jour": jour,
                              **{nom: d.at[fin, m] - d.at[debut, m] for nom, m in SERIES.items()}})
    return pd.DataFrame(resultats), params


def normaliser(serie):
    """Met une serie journaliere a l'echelle choisie (NORMALISATION)."""
    serie = np.asarray(serie, dtype=float)
    if NORMALISATION == "part_cumulee":
        total = serie.sum()
        return np.cumsum(serie) / total if total > 0 else np.zeros_like(serie)
    if NORMALISATION == "brute":
        return serie
    raise ValueError(f"Normalisation inconnue : {NORMALISATION}")


def resume(journalier, params):
    """Moyenne, ecart-type et intervalle de confiance a 95 % par jeu de parametres et par jour."""
    cles = params + ["jour"]
    g = journalier.groupby(cles)
    table = g[list(SERIES)].agg(["mean", "std", "size"])
    for nom in SERIES:
        table[(nom, "ic95")] = 1.96 * table[(nom, "std")] / np.sqrt(table[(nom, "size")])
    return table


def lire_donnees(chemin):
    donnees = pd.read_csv(chemin)
    attendu = {"jour", "cas", "deces"}
    if not attendu <= set(donnees.columns):
        sys.exit(f"Colonnes attendues dans {chemin} : {sorted(attendu)} (contrat avec la partie B).")
    donnees = donnees.sort_values("jour")
    if len(donnees) != NB_JOURS:
        sys.exit(f"{chemin} doit contenir {NB_JOURS} jours, pas {len(donnees)}.")
    return donnees


def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))


def comparer(journalier, params, donnees):
    """RMSE entre la serie moyenne du modele et les donnees, pour chaque jeu de parametres."""
    moyennes = journalier.groupby(params + ["jour"])[list(SERIES)].mean().reset_index()
    lignes = []
    groupes = moyennes.groupby(params) if params else [((), moyennes)]
    for cle, d in groupes:
        d = d.sort_values("jour")
        cle = cle if isinstance(cle, tuple) else (cle,)
        ligne = dict(zip(params, cle))
        for nom in SERIES:
            ligne[f"rmse_{nom}"] = rmse(normaliser(d[nom]), normaliser(donnees[nom]))
        lignes.append(ligne)
    return pd.DataFrame(lignes)


def figure(journalier, params, donnees, chemin):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, len(SERIES), figsize=(10, 4))
    jours = np.arange(NB_JOURS)
    groupes = journalier.groupby(params) if params else [((), journalier)]
    for cle, d in groupes:
        etiquette = ", ".join(f"{p}={v}" for p, v in zip(params, cle if isinstance(cle, tuple) else (cle,))) or "modele"
        for ax, nom in zip(axes, SERIES):
            # Courbe = serie moyenne normalisee, exactement celle que compare la RMSE.
            moyenne = normaliser(d.groupby("jour")[nom].mean().sort_index())
            ax.plot(jours, moyenne, label=etiquette)
            # Bande = 10e-90e centile des simulations, sans celles qui n'ont aucun evenement
            # (leur part cumulee n'est pas definie).
            series = [r.sort_values("jour")[nom] for _, r in d.groupby("run")]
            par_run = np.array([normaliser(s) for s in series if s.sum() > 0])
            if len(par_run):
                ax.fill_between(jours, *np.percentile(par_run, [10, 90], axis=0), alpha=0.2)
    for ax, nom in zip(axes, SERIES):
        ax.plot(jours, normaliser(donnees[nom]), "k--", label="donnees")
        ax.set_title(nom)
        ax.set_xlabel("jour")
        ax.set_ylabel(NORMALISATION)
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(chemin, dpi=120)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("table")
    p.add_argument("donnees", nargs="?")
    p.add_argument("--seuil", type=float, default=SEUIL_RMSE)
    p.add_argument("--figure", type=Path)
    p.add_argument("--demo", action="store_true", help="compare le modele a sa propre moyenne")
    args = p.parse_args()

    journalier, params = series_journalieres(lire_table(args.table))
    print(f"{journalier['run'].nunique()} simulations ; parametres varies : {params or 'aucun'}")
    print(resume(journalier, params).round(3).to_string(max_rows=12))

    if args.demo:
        donnees = journalier.groupby("jour")[list(SERIES)].mean().reset_index()
        params_demo = []
        journalier = journalier.assign(**{p: 0 for p in params}) if params else journalier
        ecarts = comparer(journalier, params_demo, donnees)
    elif args.donnees:
        donnees = lire_donnees(args.donnees)
        ecarts = comparer(journalier, params, donnees)
    else:
        return
    print(ecarts.round(4).to_string(index=False))

    if args.figure:
        figure(journalier, [] if args.demo else params, donnees, args.figure)
        print(f"figure : {args.figure}")

    if args.seuil is None:
        print("Pas de verdict : SEUIL_RMSE n'est pas fixe (a decider en equipe avant la calibration).")
        return
    for _, ligne in ecarts.iterrows():
        ok = all(ligne[f"rmse_{nom}"] <= args.seuil for nom in SERIES)
        print({k: float(ligne[k]) for k in params}, "valide" if ok else "non valide", f"(seuil {args.seuil})")


if __name__ == "__main__":
    main()
