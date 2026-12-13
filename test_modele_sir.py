import individu
from modele_sir import ModeleSIR
from parametres import ParametresSIR, PopulationInitiale
from types import SimpleNamespace # Permet de créer un faux objet avec les deux variables nécessaires pour ModeleSIR

# Initialisation de la population

# Définition des paramètres
parametres = ParametresSIR()
population = PopulationInitiale(parametres, infectes_initiaux = 20, retablis_initiaux = 5)

# Création de la liste de 100 individus, 20 infectés, 5 rétablis et 75 susceptibles
individus = []

# Création des individus susceptibles
for i in range(population.nb_susceptibles_initiaux):
    individus.append(individu.Individu(i,"S"))

# Création des individus infectés
nb_individus = population.nb_susceptibles_initiaux
for i in range(nb_individus, nb_individus + population.infectes_initiaux):
    individus.append(individu.Individu(i, "I"))

# Création des individus rétablis
nb_individus = population.nb_susceptibles_initiaux + population.infectes_initiaux
for i in range(nb_individus, nb_individus + population.retablis_initiaux):
    individus.append(individu.Individu(i, "R"))

modele1 = ModeleSIR(individus, parametres)

# Tests de la classe ModeleSIR
def test_compter():
    """Teste si la méthode compter fonctionne"""
    assert modele1.compter() == {'S': 75, 'I': 20, 'R': 5}

def test_probabilite_infection():
    """Teste si la méthode probabilite_infection fonctionne"""
    probabilite = 1.0 - (1.0 - ((1.3*(1/6))/100))**20
    assert modele1.probabilite_infection(20) == probabilite

    # Si le nombre d'infecté est de 0
    assert modele1.probabilite_infection(0) == 0.0

    # Si la population est vide
    modele2 = ModeleSIR([], parametres)
    assert modele2.probabilite_infection(20) == 0.0


def test_population_constante():
    """Teste si la population totale reste constante après application de la méthode etape"""
    for _ in range(10):
        modele1.etape()
    nb_total = modele1.compter()["S"] + modele1.compter()["I"] + modele1.compter()["R"]
    assert nb_total == 100

def test_infection():
    """Teste si la méthode etape effectue bien le changement vers l'état infecté"""
    individus_infectes = [individu.Individu(0,"S"),individu.Individu(1,"I")]
    
    parametres2 = SimpleNamespace(taux_transmission=1.0, taux_retablissement = 0.0) 
    modele = ModeleSIR(individus_infectes, parametres2,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":2,"R":0}

def test_guerison():
    """Teste si la méthode etape effectue bien le changement vers l'état guéri"""
    individus_infectes = [individu.Individu(0,"I"),individu.Individu(1,"I")]
    
    parametres3 = SimpleNamespace(taux_transmission=0.3, taux_retablissement = 1.0)
    modele = ModeleSIR(individus_infectes, parametres3,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":0,"R":2}

def test_reproductibilite():
    """Teste si les résultats sont reproductibles sur deux populations identiques avec des paramètres identiques lorsque l'on fixe la graine"""
    parametres4 = SimpleNamespace(taux_transmission=1.0, taux_retablissement = 0.0)

    individus1 = [individu.Individu(i,"S" if i < 8 else "I") for i in range(10)]
    individus2 = [individu.Individu(i,"S" if i < 8 else "I") for i in range(10)]
    
    modele3 = ModeleSIR(individus1, parametres4, graine=123)
    modele4 = ModeleSIR(individus2, parametres4, graine=123)

    etape1 = modele3.etape()
    etape2 = modele4.etape()

    assert etape1 == etape2
