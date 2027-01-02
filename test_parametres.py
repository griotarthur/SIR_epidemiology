import parametres
import pytest

#############################################
#     Tests de la classe ParametresSIR      
#############################################

# Tests des valeurs par défaut

def test_defaut():
    """Teste si la classe est correctement initialisée avec les valeurs par défaut"""
    ex1 = parametres.ParametresSIR()
    assert ex1.population == 1200
    assert ex1.infectes_initiaux == 20
    assert ex1.retablis_initiaux == 0
    assert ex1.exposes_initiaux == 0
    assert ex1.succeptibles_initiaux == 1180

# Teste les effectifs initiaux

def test_population():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de la population initiale est invalide"""
    with pytest.raises(ValueError, match = "La population doit être positive."):
        parametres.ParametresSIR(population=-10)

    with pytest.raises(ValueError, match = "La population doit être positive."):
        parametres.ParametresSIR(population=0)

    with pytest.raises(ValueError, match = "Les effectifs doivent être des entiers."):
        parametres.ParametresSIR(population=100.5)

def test_infectes_initiaux():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut infectes_initiaux est invalide"""
    with pytest.raises(ValueError, match = "Le nombre d'infectés doit être positif."):
        parametres.ParametresSIR(infectes_initiaux=-10)

def test_retablis_initiaux():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut retablis_initiaux est invalide"""
    with pytest.raises(ValueError, match = "Le nombre de rétablis doit être positif."):
        parametres.ParametresSIR(retablis_initiaux=-10)

def test_exposes_initiaux():
    """Teste si la classe renvoit bien une erreur lorsque la valeur de l'attribut exposes_initiaux est invalide"""
    with pytest.raises(ValueError, match = "Le nombre d’exposés doit être positif."):
        parametres.ParametresSIR(exposes_initiaux=-10)

def test_calcul_susceptibles_initiaux():
    """Teste si l'attribut susceptibles_initiaux est correctement initialisé"""
    ex1 = parametres.ParametresSIR()
    assert ex1.succeptibles_initiaux == 1180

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

# Tests des modifications des paramètres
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

def test_modification_exposes_initiaux():
    """Teste la modification de l'attribut exposes_initiaux"""
    ex1 = parametres.ParametresSIR()
    ex1.exposes_initiaux = 5
    assert ex1.exposes_initiaux == 5

# Tests sur le calcul des taux

def test_taux_retablissement():
    """Teste si le calcul du taux de rétablissement est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    assert ex1.taux_retablissement == 1/6

def test_taux_transmission():
    """Teste si le calcul du taux de transmission est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    calcul_transmission = 1.7*0.1670843776
    assert round(ex1.taux_transmission,4) == round(calcul_transmission,4)

def test_taux_incubation():
    """Teste si le calcul du taux d'incubation est correct"""
    ex1 = parametres.ParametresSIR(population=100,infectes_initiaux=10,retablis_initiaux=0)
    assert ex1.taux_incubation == 1.0/2.0

def test_taux_fin_immunite():
    """Teste si le calcul du taux de fin d'immunite est correct"""
    ex1 = parametres.ParametresSIR(duree_immunite=240.0)
    assert ex1.taux_fin_immunite == 1.0/240.0

def test_taux_fin_immunite_durable():
    """Teste si le taux de fin d'immunite est égal à 0 lorsque la duree d'immunité n'est pas renseignée"""
    ex1 = parametres.ParametresSIR()
    assert ex1.taux_fin_immunite == 0.0

# Tests des proportions d'âge

def test_proportions_ages():
    """Teste si l'attribut facteurs_ages est bien initialisé"""
    ex1 = parametres.ParametresSIR()

    assert isinstance(ex1.proportions_ages,dict)
    assert set(ex1.proportions_ages.keys()) == {"enfant","adulte","vieux"}
    
    for value in ex1.proportions_ages.values():
        assert isinstance(value, float)
        assert 0 <= value <= 1
    
    assert ex1.proportions_ages["enfant"] + ex1.proportions_ages["adulte"] + ex1.proportions_ages["vieux"] == 1.0

def test_proportions_age_incompatible():
    """Teste si une erreur est bien retournée lorsque la somme des effectifs de chaque catégorie d'âge n'est pas égale à 1."""
    with pytest.raises(ValueError, match = "La somme des proportions d'âges doit valoir 1."):
        parametres.ParametresSIR(proportions_ages={"enfant":0.5,"adulte":0.2,"vieux":0.5})

def test_proportions_age_categorie_manquante():
    """Teste si une erreur est bien retournée lorsqu'une catégorie d'âge est manquante."""
    with pytest.raises(ValueError, match = "Proportions d’âges invalides."):
        parametres.ParametresSIR(proportions_ages={"enfant":0.5,"vieux":0.5})

def test_proportions_ages_negatives():
    """Teste si une erreur est bien retournée lorsqu'une proportion d'âge est négative."""
    with pytest.raises(ValueError, match = "Proportions d’âges invalides."):
        parametres.ParametresSIR(proportions_ages={"enfant":-0.2, "adulte":0.4,"vieux":0.8})

# Tests des facteurs d'âge

def test_facteurs_ages_defaut():
    """Teste la structure de l'attribut facteurs_transmission_ages et si les valeurs associées à chaque clé de l'attribut ponderations_age ont bien une valeur de 1 par défaut"""
    ex1 = parametres.ParametresSIR()
    assert isinstance(ex1.facteurs_transmission_ages,dict)
    assert set(ex1.facteurs_transmission_ages.keys()) == {"enfant","adulte","vieux"}
    
    for value in ex1.facteurs_transmission_ages.values():
        assert isinstance(value, float)
    assert ex1.facteurs_transmission_ages["enfant"] == 1.4
    assert ex1.facteurs_transmission_ages["adulte"] == 1.0
    assert ex1.facteurs_transmission_ages["vieux"] == 1.2


def test_facteurs_ages_negatif():
    """Teste si une erreur est bien retournée lorsqu'un coefficient est négatif."""
    with pytest.raises(ValueError, match = "Les facteurs d’âges doivent être positifs."):
        parametres.ParametresSIR(facteurs_transmission_ages={"enfant":1.0, "adulte":-2.0, "vieux":1.0})

# Tests des lieux

def test_nb_lieux_defaut():
    """Teste si l'attribut nb_lieux est correctement initialisé avec les valeurs par défaut"""
    ex1 = parametres.ParametresSIR()

    assert isinstance(ex1.nb_lieux, dict)
    assert ex1.nb_lieux == {"foyer":200, "ecole":4,"travail":6,"commerces":1}

def test_nb_lieux_invalide():
    """Teste si une erreur est bien retournée lorsque la valeur de l'attribut nb_lieux est invalide."""
    with pytest.raises(ValueError, match = "Il faut au moins un lieu de chaque type."):
        parametres.ParametresSIR(nb_lieux={"foyer":0, "ecole":1,"travail":1})

    with pytest.raises(ValueError, match = "Il faut au moins un lieu de chaque type."):
        parametres.ParametresSIR(nb_lieux={"foyer":"40", "ecole":1,"travail":1})

def test_lieu_manquant():
    """Teste si une erreur est bien retournée lorsque un des lieux est manquant."""
    with pytest.raises(ValueError, match = "Il faut au moins un lieu de chaque type."):
            parametres.ParametresSIR(nb_lieux={"foyer":40, "ecole":1})

# Tests des mesures de prévention

def test_couverture_vaccinale():
    """Teste si l'attribut couverture_vaccinale est correct"""
    ex1 = parametres.ParametresSIR()
    assert isinstance(ex1.couverture_vaccinale,float)
    assert 0 <= ex1.couverture_vaccinale <= 1

def test_couverture_vaccinale_invalide():
    """Teste si une erreur est retournée lorsque l'attribut couverture_vaccinale est invalide"""
    with pytest.raises(ValueError, match = "couverture_vaccinale doit être entre 0 et 1."):
        parametres.ParametresSIR(couverture_vaccinale=-1)

def test_efficacite_vaccin():
    """Teste si l'attribut efficacite_vaccin est correct"""
    ex1 = parametres.ParametresSIR()
    assert isinstance(ex1.efficacite_vaccin,float)
    assert 0 <= ex1.efficacite_vaccin <= 1

def test_efficacite_vaccin_invalide():
    """Teste si une erreur est retournée lorsque l'attribut efficacite_vaccin est invalide"""
    with pytest.raises(ValueError, match = "efficacite_vaccin doit être entre 0 et 1."):
        parametres.ParametresSIR(efficacite_vaccin=-1)

def test_proportion_masques():
    """Teste si l'attribut proportion_masques est correct"""
    ex1 = parametres.ParametresSIR()
    assert 0 <= ex1.proportion_masques <= 1

def test_proportion_masques_invalide():
    """Teste si une erreur est retournée lorsque l'attribut proportion_masques est invalide"""
    with pytest.raises(ValueError, match = "proportion_masques doit être entre 0 et 1."):
        parametres.ParametresSIR(proportion_masques=-1)

def test_efficacite_masque():
    """Teste si l'attribut efficacite_masque est correct"""
    ex1 = parametres.ParametresSIR()
    assert 0<=ex1.efficacite_masque <= 1

def test_efficacite_masque_invalide():
    """Teste si une erreur est retournée lorsque l'attribut efficacite_masque est invalide"""
    with pytest.raises(ValueError, match = "efficacite_masque doit être entre 0 et 1."):
        parametres.ParametresSIR(efficacite_masque=-1)

def test_proba_isolement():
    """Teste si l'attribut proba_isolement est correct"""
    ex1 = parametres.ParametresSIR()
    assert 0 <= ex1.proba_isolement <= 1 

def test_proba_isolement_invalide():
    """Teste si une erreur est retournée lorsque l'attribut proba_isolement est invalide"""
    with pytest.raises(ValueError, match = "proba_isolement doit être entre 0 et 1."):
        parametres.ParametresSIR(proba_isolement=-1)

#############################################
#   Tests de la classe PopulationInitiale      
#############################################

def test_defaut():
    """Teste si la valeur des attributs correspond bien aux valeurs par défaut"""
    parametres1 = parametres.ParametresSIR()
    population1 = parametres.PopulationInitiale(parametres1)
    assert population1.population == 1200
    assert population1.infectes_initiaux == 20
    assert population1.retablis_initiaux == 0
    assert population1.exposes_initiaux == 0
    assert population1.nb_susceptibles_initiaux == 1180

    assert isinstance(population1.effectifs_ages, dict)

# Modification des paramètres
def test_modification_infectes():
    """Teste la modification de l'attribut infectes_initiaux"""
    population1 = parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=50)
    assert population1.infectes_initiaux == 50
    assert population1.nb_susceptibles_initiaux == 1150

def test_modification_retablis():
    """Teste la modification de l'attribut retablis_initiaux"""
    population1 = parametres.PopulationInitiale(parametres.ParametresSIR(),retablis_initiaux=5)
    assert population1.retablis_initiaux == 5
    assert population1.nb_susceptibles_initiaux == 1175

def test_modification_exposes():
    """Teste la modification de l'attribut exposes_initiaux"""
    population1 = parametres.PopulationInitiale(parametres.ParametresSIR(exposes_initiaux=5))
    assert population1.exposes_initiaux == 5
    assert population1.nb_susceptibles_initiaux == 1175

# Vérification des erreurs

def test_infectes_negatif():
    """Teste si une erreur est bien retournée lorsqu'une valeur négative est attribuée à l'attribut infectes_initiaux"""
    with pytest.raises(ValueError, match = "Les effectifs ne peuvent pas être négatifs."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=-10)

def test_retablis_negatif():
    """Teste si une erreur est bien retournée lorsqu'une valeur négative est attribuée à l'attribut retablis_initiaux"""
    with pytest.raises(ValueError, match = "Les effectifs ne peuvent pas être négatifs."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),retablis_initiaux=-10)

def test_effectif_incompatible():
    """Teste si une erreur est bien retournée lorsque la valeur de l'attribut infectes_initiaux et de retablis_initiaux dépassent l'effectif total"""
    with pytest.raises(ValueError, match = "Les effectifs dépassent la population."):
        parametres.PopulationInitiale(parametres.ParametresSIR(),infectes_initiaux=1180,retablis_initiaux=100)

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
    assert population1.nb_susceptibles_initiaux == 1160

# Vérifier que population est égale à infectés, retablis et susceptibles
def test_population_compatible():
    """Teste si la somme des effectifs correspond bien à l'effectif de la population"""
    parametres1 = parametres.ParametresSIR()
    population1 = parametres.PopulationInitiale(parametres1,infectes_initiaux=20, retablis_initiaux=20)
    effectif_total = population1.infectes_initiaux + population1.retablis_initiaux + population1.exposes_initiaux + population1.nb_susceptibles_initiaux
    assert effectif_total == population1.population

# Tests effectifs par age

def test_effectifs_age():
    """Teste si les effectifs d'age par défaut sont corrects"""
    population1=parametres.PopulationInitiale(parametres.ParametresSIR())
    assert population1.effectifs_ages == {"enfant":240,"adulte":720,"vieux":240}

def test_somme_effectifs_ages():
    """Teste si la somme des effectifs d'age correspond bien à l'effectif de la population"""
    population1=parametres.PopulationInitiale(parametres.ParametresSIR(population=102))
    assert sum(population1.effectifs_ages.values()) == 102

def test_effectifs_age_arrondi():
    """Teste si le reste de l'arrondi lors du calcul des effectifs est attribué aux adultes"""
    population1=parametres.PopulationInitiale(parametres.ParametresSIR(population=102))
    assert population1.effectifs_ages["enfant"] == 20
    assert population1.effectifs_ages["adulte"] == 62
    assert population1.effectifs_ages["vieux"] == 20
