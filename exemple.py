import matplotlib.pyplot as plt
from individu import Individu
import random
import argparse

# Parametres
parser = argparse.ArgumentParser(
description="Permet de créer et enregistrer une figure simulant de simulation SIR.",
epilog="arthur"
)

parser.add_argument(
'-o', '--output', type=str,
help="Nom du fichier de sortie, à faire correspondre avec la méthode utilisé. 'CA.dumped' pour generalized et 'BF.dumped' pour bf."
)

parser.add_argument(
'-pop', '--population', default=200, type=int,
choices=['generalized', 'bf'],
help="La méthode d'indexation utilisée."
)

parser.add_argument(
'-ps', '--proportion_sensible', default=0.95, type=float,
help="La proportions de personne sensible au début de la simulation."
)

parser.add_argument(
'-pi', '--proportion_infecte', default=0.05, type=float,
help="La proportions de personne infecté au début de la simulation."
)

parser.add_argument(
'-pr', '--proportion_resistant', default=0, type=float,
help="La proportions de personne résistante au début de la simulation."
)

parser.add_argument(
'-ks', '--taux_sensibilisation', default=0.001, type=float,
help="Le taux, allant de 0 à 1, de résistant qui se sensibilise."
)

parser.add_argument(
'-ki', '--taux_infection', default=0.05, type=float,
help="Le taux, allant de 0 à 1, de sensible qui s'infecte."
)

parser.add_argument(
'-kr', '--taux_recuperation', default=0.2, type=float,
help="Le taux, allant de 0 à 1, d'infecté qui se récupère."
)

parser.add_argument(
'-t', '--temps', default=30, type=int,
help="Le nombre de jour simulé."
)
args = parser.parse_args()
if args.proportion_sensible +args.proportion_infecte + args.proportion_resistant != 1:
    raise ValueError("Les taux de SIR dans la populations initial n'est pas égale à 1.")

k = {'R':args.taux_sensibilisation,
     'I':args.taux_recuperation,
     'S':args.taux_infection}

carte = {'maison':set(),
         'travail':set()}

SIR_set = {'S':set(),
           'I': set(),
           'R': set()}

# Initialisation
etat_initial = ['S' for _ in range(int(args.proportion_sensible*args.population))] + \
['I' for _ in range(int(args.proportion_infecte*args.population))] +\
['R' for _ in range(int(args.proportion_resistant*args.population))] 
if len(etat_initial) < args.population :
    etat_initial += ['S' for _ in range(args.population - len(etat_initial))]
elif len(etat_initial) > args.population :
    etat_initial = etat_initial[:args.population]

random.shuffle(etat_initial)

for i, etat in enumerate(etat_initial):
    individu = Individu(id = i, etat = etat)
    carte['maison'].add(individu)
    SIR_set[etat].add(individu)

# Simulation
df = {'jour': [0],
    'S': [len(SIR_set['S'])],
    'I': [len(SIR_set['I'])],
    'R': [len(SIR_set['R'])]}

# Boucle de jours
for i in range(args.temps):
    # Un jour
    for temp in ['journee', 'soir']:
        new_carte = {'maison':set(),
                    'travail':set()}
        
        new_SIR_set = {'S':set(),
                       'I': set(),
                       'R': set()}
        
        for places, peoples in carte.items():
            # On vérifie si un infecté est présent.
            foyer = not SIR_set['I'].isdisjoint(peoples)
            for individu in peoples:
                luck = random.random()
                if foyer and individu.get_etat() == 'S' and luck < k['S']:
                    individu.change_etat('I')

                elif individu.get_etat() == 'I' and luck < k['I']:
                    individu.change_etat('R')
                    
                elif individu.get_etat() == 'R' and luck < k['R']:
                    individu.change_etat('S')   

                new_SIR_set[individu.get_etat()].add(individu)   

                new_carte[individu.get_time_localisation(temp)].add(individu)
        SIR_set = new_SIR_set
        carte = new_carte
    # A la fin du jour on enregistre les données
    df['jour'].append(i + 1)
    df['S'].append(len(SIR_set['S']))
    df['I'].append(len(SIR_set['I']))
    df['R'].append(len(SIR_set['R']))




fig, axs = plt.subplots()
axs.stackplot(df['jour'], df['I'], df['S'], df['R'], colors = ['red', 'yellow', 'green'], labels = ['Infecté', 'Sensible', 'Résistant'])
axs.set_xlabel('Temps en jour')
axs.set_ylabel("Nombre d'individus")
axs.set_title(f"Ki = {k['S']}, Kr = {k['I']}, Ks {k['R']}")
axs.legend(loc = 'center left', bbox_to_anchor = (1, 0.5))
plt.tight_layout()
if args.output != None:
    fig.savefig(args.output, dpi=300)
plt.show()

# Question : Une personne qui rentre dans une piece remplie de malade a plus de chance de tomber malade, comment moduler le taux ?
# Question : Si l'on doit simuler la journée heure par heure est-ce que cela signifie que l'on doit trouver des taux horraires ?
# Question : Si une doit produire une population initiale représentative avec des familles, des parents et enfants partageant la même maison comment décidé.
# Question : Une des mesure est la fermeture des écoles, il faudrait donc une façon de reconnaitre si un lieux est fermé et de rediriger la populations.
# Question : Est-ce qu'on simule les commerces qui était une des autres mesure actionnée.
# Question :