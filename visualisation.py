import sys
import subprocess
import argparse

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib"])
    import matplotlib.pyplot as plt


"""Lance la simulation SEIR et affiche les résultats."""
from parametres import ParametresSIR
from modele_sir import construire_modele
from simulation import Simulation


def main():
    parser = argparse.ArgumentParser(description="Tableau de bord animé SEIR")
    parser.add_argument("--population", type=int, default=1200)
    parser.add_argument("--infecte", type=int, default=20)
    parser.add_argument("--output", type=str, default=None)
    parser.add_argument("--jours", type=int, default=90)
    parser.add_argument("--graine", type=int, default=42)
    parser.add_argument("--masques", type=float, default=0.0)
    parser.add_argument("--vaccin", type=float, default=0.0)
    parser.add_argument("--isolement", type=float, default=0.0)
    parser.add_argument("--fermeture-ecoles", action="store_true")
    args = parser.parse_args()
    para = ParametresSIR(population=args.population, infectes_initiaux=min(args.infecte, args.population),
                      proportion_masques=args.masques, proba_isolement=args.isolement,
                      fermeture_ecoles=args.fermeture_ecoles, couverture_vaccinale=args.vaccin)
    sim = Simulation(construire_modele(para, graine=42))
    sim.lancer_simulation(nb_etapes=90)
    sim.afficher_resultats(output=f"{args.output}_EIRD_{args.population - (sim.historique['S'][-1] + sim.historique['R'][0])}")


if __name__ == "__main__":
    main()
