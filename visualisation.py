"""
Le script initialisant le modele et lançant la simulation avant d'effectuer une visualisation.
"""
import random
from individu import Individu
from parametres import PopulationInitiale, ParametresSIR
from modele_sir import *
from simulation import Simulation

# Initialisation du système
para = ParametresSIR()
pop_para = PopulationInitiale(parametres=para)
pop = ['S' for _ in range(pop_para.nb_susceptibles_initiaux)]
pop += ['R' for _ in range(pop_para.retablis_initiaux)]
pop += ['I' for _ in range(pop_para.infectes_initiaux)]
# On véréifie que les proportions sont respecté
random.shuffle(pop)
indivus_initiaux = []
for i, etat in enumerate(pop):
    indivus_initiaux.append(Individu(id=i, 
                                     etat=etat))
model = ModeleSIR(individus=indivus_initiaux,
                  parametres=para)
#  Lancement de la simulation
sim = Simulation(model)
sim.lancer_simulation(nb_etapes=90) #90 jours = 3 mois = 1 saison
sim.afficher_resultats()