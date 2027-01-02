import modele_sir
import parametres
import simulation
import pytest
import individu
import re

#############################################
#     Tests de la classe Simulation    
#############################################

def test_initialisation():
    """Teste si l'initialisation des attributs est correcte"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    assert simulation1.population_totale == 1200
    assert simulation1.historique == {"S":[parametre1.succeptibles_initiaux],"E":[parametre1.exposes_initiaux],"I" : [parametre1.infectes_initiaux], "R":[parametre1.retablis_initiaux],"D":[0]}

# Tests de la méthode enregister_etat()

def test_enregistrement_etat():
     """Teste si la méthode enregistrement_etat retourne une erreur lorsque la taille de la population ne correspond pas à la somme des effectifs des groupes S, I et R"""
     parametre1 = parametres.ParametresSIR()
     liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
     modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
     simulation1= simulation.Simulation(modele1)
     simulation1.population_totale = 150
     with pytest.raises(ValueError, match = "La taille de la population n'est plus la même."):
        simulation1.enregistrer_etat()

def test_population():
    """Teste si la population est bien conservée après plusieurs étapes"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    simulation1.lancer_simulation(15)
    total = simulation1.historique["S"][15] + simulation1.historique["E"][15] + simulation1.historique["I"][15] + simulation1.historique["R"][15] + simulation1.historique["D"][15]
    assert total == simulation1.population_totale


# Tests de la méthode lancer_simulation()
def test_nb_etape_negatif():
    """Teste si la méthode lancer_simulation retourne une erreur lorsque le nombre d'étape n'est pas un entier positif"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    with pytest.raises(ValueError, match = re.escape("nb_etapes : (int) >= 0")):
        simulation1.lancer_simulation(nb_etapes=-5)
    with pytest.raises(ValueError, match = re.escape("nb_etapes : (int) >= 0")):
        simulation1.lancer_simulation(nb_etapes=5.5)

def test_simulation_0_etape():
    """Teste la méthode lancer_simulation avec 0 étape"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    historique1 = simulation1.lancer_simulation(0)
    assert historique1["S"] == [1180]
    assert historique1["R"] == [0]
    assert historique1["I"] == [20]
    assert historique1["E"] == [0]
    assert historique1["D"] == [0]

def test_simulation_1_etape():
    """Teste la méthode lancer_simulation avec 1 étape"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    historique1 = simulation1.lancer_simulation(1)
    assert len(historique1["S"]) == 2
    assert len(historique1["R"]) == 2
    assert len(historique1["I"]) == 2
    assert len(historique1["E"]) == 2
    assert len(historique1["D"]) == 2

def test_simulation_10_etape():
    """Teste la méthode lancer_simulation avec 10 étapes"""
    parametre1 = parametres.ParametresSIR()
    liste_individu = ([individu.Individu(i,"I") for i in range(parametre1.infectes_initiaux)] + [individu.Individu(i,"S") for i in range(parametre1.infectes_initiaux,parametre1.succeptibles_initiaux+parametre1.infectes_initiaux)])
    modele1 = modele_sir.ModeleSIR(liste_individu, parametre1)
    simulation1= simulation.Simulation(modele1)
    historique1 = simulation1.lancer_simulation(10)
    assert len(historique1["S"]) == 11
    assert len(historique1["R"]) == 11
    assert len(historique1["I"]) == 11
    assert len(historique1["E"]) == 11
    assert len(historique1["D"]) == 11
