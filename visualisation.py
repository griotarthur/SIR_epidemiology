import sys
import subprocess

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
    para = ParametresSIR()
    sim = Simulation(construire_modele(para, graine=42))
    sim.lancer_simulation(nb_etapes=90)
    sim.afficher_resultats()


if __name__ == "__main__":
    main()
