import parametres
import pytest

#############################################
#     Tests de la classe ParametresSIR      
#############################################

# Teste les erreurs lorsque les attributs sont invalides

def test_population():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de la population initiale est invalide"""
    with pytest.raises(ValueError, match = "La population doit être positive."):
        parametres.ParametresSIR(population=-10)

    with pytest.raises(ValueError, match = "La population doit être positive."):
        parametres.ParametresSIR(population=0)

def test_infectes_initiaux():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut infectes_initiaux est invalide"""
    with pytest.raises(ValueError, match = "Le nombre d'infectés doit être positif."):
        parametres.ParametresSIR(infectes_initiaux=-10)

def test_retablis_initiaux():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut retablis_initiaux est invalide"""
    with pytest.raises(ValueError, match = "Le nombre de rétablis doit être positif."):
        parametres.ParametresSIR(retablis_initiaux=-10)

def test_calcul_susceptibles_initiaux():
    """Teste si l'attribut susceptibles_initiaux est correctement initialisé"""
    ex1 = parametres.ParametresSIR()
    assert ex1.succeptibles_initiaux == 70
    ex1.population == 200

def test_conditions_incompatibles():
    """Teste si la classe renvoit bien une erreur lorsque le nombre d'infectés et de rétablis est incompatible avec la population initiale"""
    with pytest.raises(ValueError, match = "Conditions initiales incompatibles."):
        parametres.ParametresSIR(population=100, infectes_initiaux=60, retablis_initiaux=60)
    ex1 = parametres.ParametresSIR()
    assert ex1.infectes_initiaux + ex1.retablis_initiaux + ex1.succeptibles_initiaux == ex1.population
    
def test_pas_de_temps():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut pas_de_temps est invalide"""
    with pytest.raises(ValueError, match = "Le pas de temps doit être positif."):
        parametres.ParametresSIR(pas_temps=-10)
    with pytest.raises(ValueError, match = "Le pas de temps doit être positif."):
        parametres.ParametresSIR(pas_temps=0)

def test_duree_contagiosite():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut duree_contagiosite est invalide"""
    with pytest.raises(ValueError, match = "La durée de contagiosité doit être positive."):
        parametres.ParametresSIR(duree_contagiosite=-10)
    with pytest.raises(ValueError, match = "La durée de contagiosité doit être positive."):
            parametres.ParametresSIR(duree_contagiosite=0)

def test_duree_incubation():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut duree_incubation est invalide"""
    with pytest.raises(ValueError, match = "La durée d'incubation doit être positive."):
        parametres.ParametresSIR(duree_incubation=-10)

def test_duree_symptomes():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut duree_symptomes est invalide"""
    with pytest.raises(ValueError, match = "La durée des symptômes doit être positive."):
        parametres.ParametresSIR(duree_symptomes=-10)

def test_duree_immunite():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut duree_immunite est invalide"""
    with pytest.raises(ValueError, match = "La durée d'immunite doit être positive."):
        parametres.ParametresSIR(duree_immunite=-10)

def test_R0():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut R0 est invalide"""
    with pytest.raises(ValueError, match = "R0 doit être positif."):
        parametres.ParametresSIR(R0=-10)


# Tests sur les modifications des paramètres
def test_changement_parametres():
    """Teste si la valeur des attributs correspond bien aux valeurs données en paramètre de la classe"""
    ex1 = parametres.ParametresSIR(population=200,infectes_initiaux=20,retablis_initiaux=10)
    assert ex1.population == 200
    assert ex1.infectes_initiaux == 20
    assert ex1.retablis_initiaux == 10
    assert ex1.succeptibles_initiaux == 170

def test_modification_population():
    """Teste la modification de l'attribut population"""
    ex1 = parametres.ParametresSIR()
    ex1.population = 200
    assert ex1.population == 200

def test_modification_infectes_initiaux():
    """Teste la modification de l'attribut infectes_initiaux"""
    ex1 = parametres.ParametresSIR()
    ex1.infectes_initiaux = 30
    assert ex1.infectes_initiaux == 30

def test_modification_retablis_initiaux():
    """Teste la modification de l'attribut retablis_initiaux"""
    ex1 = parametres.ParametresSIR()
    ex1.retablis_initiaux = 5
    assert ex1.retablis_initiaux == 5


# Test vérification du calcul des taux

def test_taux_fin_immunite():
    """Teste si le calcul du taux de fin d'immunite est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    assert ex1.taux_fin_immunite == 1/ex1.duree_immunite

def test_taux_retablissement():
    """Teste si le calcul du taux de rétablissement est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    assert ex1.taux_retablissement == 1/6

def test_taux_transmission():
    """Teste si le calcul du taux de transmission est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    assert ex1.taux_transmission == 1.3/6

#############################################
#   Tests de la classe PopulationInitiale      
#############################################

def test_defaut():
    """Teste si la valeur des attributs correspond bien aux valeurs par défaut"""
    parametres1 = parametres.ParametresSIR()
    population1 = parametres.PopulationInitiale(parametres1)
    assert population1.population == 100
    assert population1.infectes_initiaux == 10
    assert population1.retablis_initiaux == 0

# Modification des paramètres
def test_modification_infectes():
    """Teste la modification de l'attribut infectes_initiaux"""
    population1 = parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=20)
    assert population1.infectes_initiaux == 20
    assert population1.nb_susceptibles_initiaux == 80

def test_modification_retablis():
    """Teste la modification de l'attribut retablis_initiaux"""
    population1 = parametres.PopulationInitiale(parametres.ParametresSIR(),retablis_initiaux=5)
    assert population1.retablis_initiaux == 5
    assert population1.nb_susceptibles_initiaux == 85

# Vérification des erreurs

def infectes_negatif():
    """Teste si une erreur est bien retournée lorsqu'une valeur négative est attribuée à l'attribut infectes_initiaux"""
    with pytest.raises(ValueError, match = "Les effectifs ne peuvent pas être négatifs."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=-10)

def retablis_negatif():
    """Teste si une erreur est bien retournée lorsqu'une valeur négative est attribuée à l'attribut retablis_initiaux"""
    with pytest.raises(ValueError, match = "Les effectifs ne peuvent pas être négatifs."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),retablis_initiaux=-10)

def effectif_incompatible():
    """Teste si une erreur est bien retournée lorsque la valeur de l'attribut infectes_initiaux et de retablis_initiaux dépassent l'effectif total"""
    with pytest.raises(ValueError, match = "Les effectifs dépassent la population."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=80,retablis_initiaux=30)

def test_infectes_integers():
    """Teste si une erreur est bien retournée lorsque la valeur attribuée à l'attribut infectes_initiaux n'est pas un entier"""
    with pytest.raises(ValueError, match = "Le nombre d'infectés doit être un entier."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=5.5)

def test_retablis_integers():
    """Teste si une erreur est bien retournée lorsque la valeur attribuée à l'attribut retablis_initiaux n'est pas un entier"""
    with pytest.raises(ValueError, match = "Le nombre de rétablis doit être un entier."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),retablis_initiaux=5.5)

# Vérifier calcul des susceptibles
def test_calcul_susceptibles():
    """Teste si le calcul du nombre d'individu susceptible est correct"""
    parametres1 = parametres.ParametresSIR()
    population1 = parametres.PopulationInitiale(parametres1,infectes_initiaux=20, retablis_initiaux=20)
    assert population1.nb_susceptibles_initiaux == 60

# Vérifier que population est égale à infectés, retablis et susceptibles
def test_population_compatible():
    """Teste si la somme des effectifs correspond bien à l'effectif de la population"""
    parametres1 = parametres.ParametresSIR()
    population1 = parametres.PopulationInitiale(parametres1,infectes_initiaux=20, retablis_initiaux=20)
    effectif_total = population1.infectes_initiaux + population1.retablis_initiaux + population1.nb_susceptibles_initiaux
    assert effectif_total == population1.population