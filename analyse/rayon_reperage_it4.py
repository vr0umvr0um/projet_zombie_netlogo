"""Iteration 4 (partie B) : balayage du rayon de reperage du groupe adaptatif.

Lit la table de l'experience BehaviorSpace `it4-B-rayon` (results/it4_B_rayon.csv : strategie
"groupe adaptatif", taille-groupe = 5, 20 zombies, 30 obstacles ; rayons 0, 1, 2, 3, 5, 8 et 12 ;
graines 1 a 100 pour chaque rayon). Affiche, par rayon, les moyennes, un intervalle de confiance a
95 % des survivants et l'ecart apparie (graine par graine) au rayon 3, valeur par defaut
(portee-detection). Ecrit la synthese dans results/it4_B_rayon_synthese.csv.

Usage, depuis la racine du depot (bibliotheque standard seulement) :
    python analyse/rayon_reperage_it4.py [chemin de la table]

Pour regenerer la table (NetLogo 7.0.4) :
    "C:/Program Files/NetLogo 7.0.4/runtime/bin/java" -cp "C:/Program Files/NetLogo 7.0.4/app/*" org.nlogo.headless.Main --model Projet_zombies_base.nlogox --experiment it4-B-rayon --threads 8 --table results/it4_B_rayon.csv
"""
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / "results" / "it4_B_rayon.csv"
SYNTHESE = RACINE / "results" / "it4_B_rayon_synthese.csv"
REFERENCE = 3


def lire_table(chemin):
    lignes = chemin.read_text(encoding="utf-8").splitlines()
    debut = next(i for i, ligne in enumerate(lignes) if ligne.startswith('"[run number]"'))
    return list(csv.DictReader(lignes[debut:]))


def ic95(valeurs):
    return 1.96 * statistics.stdev(valeurs) / len(valeurs) ** 0.5 if len(valeurs) > 1 else float("nan")


def main():
    lignes = lire_table(CSV)
    par_rayon = defaultdict(dict)  # rayon -> graine -> ligne
    for l in lignes:
        graine = (int(l["[run number]"]) - 1) % 100 + 1
        par_rayon[float(l["rayon-reperage"])][graine] = l

    def f(l, cle):
        return float(l[cle])

    ref = {g: 100 * f(l, "proportion-survivants") for g, l in par_rayon[REFERENCE].items()}
    colonnes = ["rayon", "simulations", "invariants", "survivants_pct", "ic95", "ecart_vs_rayon_3", "ic95_ecart",
                "morts_attaque", "morts_famine", "retours_infectes_pct", "nourriture_par_sortie",
                "sorties_de_groupe", "plus_grand_groupe", "extinctions"]
    table = []
    for rayon in sorted(par_rayon):
        runs = par_rayon[rayon]
        surv = [100 * f(l, "proportion-survivants") for l in runs.values()]
        ecarts = [100 * f(runs[g], "proportion-survivants") - ref[g] for g in runs if g in ref]
        table.append({
            "rayon": int(rayon) if rayon.is_integer() else rayon,
            "simulations": len(runs),
            "invariants": all(l["invariants-ok?"].lower() == "true" for l in runs.values()),
            "survivants_pct": statistics.mean(surv),
            "ic95": ic95(surv),
            "ecart_vs_rayon_3": statistics.mean(ecarts),
            "ic95_ecart": ic95(ecarts) if rayon != REFERENCE else 0.0,
            "morts_attaque": statistics.mean(f(l, "nb-morts-attaque") for l in runs.values()),
            "morts_famine": statistics.mean(f(l, "nb-morts-famine") for l in runs.values()),
            # moyenne des parts par simulation, comme analyse/comparaison_strategies_it4.py
            "retours_infectes_pct": 100 * statistics.mean(
                f(l, "nb-retours-infectes") / f(l, "nb-retours") if f(l, "nb-retours") > 0 else 0.0
                for l in runs.values()),
            "nourriture_par_sortie": statistics.mean(f(l, "nourriture-par-sortie") for l in runs.values()),
            "sorties_de_groupe": statistics.mean(f(l, "nb-departs-groupes") for l in runs.values()),
            "plus_grand_groupe": int(max(f(l, "taille-max-groupe-observee") for l in runs.values())),
            "extinctions": sum(f(l, "count humains") == 0 for l in runs.values()),
        })

    with SYNTHESE.open("w", encoding="utf-8", newline="") as sortie:
        w = csv.DictWriter(sortie, fieldnames=colonnes)
        w.writeheader()
        for ligne in table:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in ligne.items()})

    print(" | ".join(colonnes))
    for ligne in table:
        print(" | ".join(f"{ligne[k]:.2f}" if isinstance(ligne[k], float) else str(ligne[k]) for k in colonnes))
    print(f"\nSynthese enregistree : {SYNTHESE}")


if __name__ == "__main__":
    main()
