from individuV5 import Individu
import pytest
import re

#############################################
#     Tests de la classe Individu      
#############################################

def test_defaut():
    """Teste les paramètres par défaut"""
    ex2 = Individu(20,"S","adulte", {"journee":"travail", "soir":"maison"} )

    assert ex2.get_mask() == False

    assert ex2.get_id_localisations("travail") == None

def test_getter():
    """Teste si les assesseurs fonctionnent"""
    ex1 = Individu(18,"S","adulte",{"journee":"travail", "soir":"maison"}, mask=True, id_travail=12)
    assert ex1.get_id() == 18
    assert ex1.get_etat() == "S"
    assert ex1.get_age() == "adulte"
    assert ex1.get_localisations() == {"journee":"travail", "soir":"maison"}
    assert ex1.get_mask() == True
    assert ex1.get_id_localisations("travail") == 12
    assert ex1.get_changement_autorise() == {'S':'E', 'E':'I','I':['D', 'R'],'R':'S'}

def test_setter():
    """Teste si les mutateurs fonctionnent"""
    ex1 = Individu(18,"S","adulte",{"journee":"travail", "soir":"maison"})
    ex1.set_id(19)
    assert ex1.get_id() == 19

    ex1.set_age("enfant")
    assert ex1.get_age() == "enfant"

    ex1.set_etat("I")
    assert ex1.get_etat() == "I"

    ex1.set_localisations({"journee":"ecole", "soir":"maison"})
    assert ex1.get_localisations() == {"journee":"ecole", "soir":"maison"}

    ex1.set_mask(True)
    assert ex1.get_mask() == True

    with pytest.raises(ValueError, match = "Le port du masque doit être un booléen : True ou False."):
        ex1.set_mask("True")

# Tests de la localisation

def test_get_time_localisations():
    """Teste de la méthode get_time_localisations qui renvoit la position en fonction du moment de la journée"""
    ex1 = Individu(18,"S","adulte",{"journee":"travail", "soir":"foyer"}, id_travail= 12)
    assert ex1.get_time_localisation("journee") == "travail_12"
    with pytest.raises(ValueError, match = "int_id = None, l'id du lieux n'a pas été donnée lors de l'initialisation."):
        ex1.get_time_localisation("soir")

def test_creneau_invalide():
    """Teste si la méthode retourne bien une erreur lorsque le créneau est invalide"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = re.escape(f"Localisation invalide: {ex1.get_localisations().keys()}")):
        ex1.get_time_localisation("nuit")

def test_localisation_invalide():
    """Teste si la méthode retourne bien une erreur lorsque la localisation est invalide"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match ="n'a pas été définit dans le dictionnaire de localisations à l'inititation"):
        ex1.get_id_localisations("musee")

def test_localisation_id():
    """Teste si chaque localisation est bien associé à son identifiant"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "commerces", "nuit":"maison"}, id_localisations= {"commerces" :1, "travail" : 12, "maison" :6})
    assert ex1.get_id_localisations("maison") == 6
    assert ex1.get_id_localisations("travail") == 12
    assert ex1.get_id_localisations("commerces") == 1

# Tests âge
def test_age_invalide():
    """Teste si la méthode retourne bien une erreur lorsque l'age est invalide"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "L'âge doit être : enfant, adulte oyu vieux."):
        ex1.set_age("bebe")


# Tests états
def test_changement_etat_autorise():
    """Teste si la méthode change_etat fonctionne"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    ex2 = Individu(18,"I","adulte",{"journee": "travail", "soir": "maison"})
    # S -> E
    ex1.change_etat("E")
    assert ex1.get_etat() == "E"

    # E -> I 
    ex1.change_etat("I")
    assert ex1.get_etat() == "I"

    # I -> R
    ex1.change_etat("R")
    assert ex1.get_etat() == "R"

    # R -> S
    ex1.change_etat("S")
    assert ex1.get_etat() == "S"

    # I -> D
    ex2.change_etat("D")
    assert ex2.get_etat() == "D"



def test_changement_etat_non_autorise():
    """Teste si la méthode change_etat retourne bien une erreur lorsque le changement n'est pas autorisé"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat de S vers R non autorise: S -> E -> I -> R -> S."):
        ex1.change_etat("R")

    # E -> S : refusé
    ex2 = Individu(18,"E","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat de E vers S non autorise: S -> E -> I -> R -> S."):
        ex2.change_etat("S")

    # E -> R : refusé
    ex3 = Individu(18,"E","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat de E vers R non autorise: S -> E -> I -> R -> S."):
        ex3.change_etat("R")

    # I -> E : refusé
    ex4 = Individu(18,"I","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat de I vers E non autorise: S -> E -> I -> R -> S."):
        ex4.change_etat("E")

    # R -> E : refusé
    ex5 = Individu(18,"R","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat de R vers E non autorise: S -> E -> I -> R -> S."):
        ex5.change_etat("E")

    # R -> D : refusé
        ex5 = Individu(18,"R","adulte",{"journee": "travail", "soir": "maison"})
        with pytest.raises(ValueError, match = "Changement d'etat de R vers D non autorise: S -> E -> I -> R -> S."):
            ex5.change_etat("D")


def test_etat_invalide():
    """Teste si la méthode retourne bien une erreur lorsque l'état est invalide"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match="Mauvaise valeur d'etat : S, E, I ou R."):
        ex1.set_etat("M")

# Tests sur les mesures de préventions

def test_vaccination():
    """Teste si la méthode immunize permet le passage à l'état R seulement si l'individu est infecté"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    ex1.immunize(filtre={"adulte":1.0})
    assert ex1.get_etat() == "R"

    ex2 = Individu(18,"R","adulte",{"journee": "travail", "soir": "maison"})
    ex2.immunize(filtre={"adulte":1.0})
    assert ex2.get_etat() == "R"

    ex3 = Individu(18,"I","adulte",{"journee": "travail", "soir": "maison"})
    ex3.immunize(filtre={"adulte":1.0})
    assert ex3.get_etat() == "I"

    ex4 = Individu(18,"E","adulte",{"journee": "travail", "soir": "maison"})
    ex4.immunize(filtre={"adulte":1.0})
    assert ex4.get_etat() == "E"

def test_vaccination_age_non_decrit():
    """Teste si la méthode immunize ne passe pas de I à R si l'age n'est pas décrit"""
    ex1 = Individu(18,"I","enfant",{"journee": "travail", "soir": "maison"})
    ex1.immunize(filtre={"adulte":1.0})
    assert ex1.get_etat() == "I"

def test_quarantaine_defaut():
    """Teste si la méthode quarantaine avec les valeurs par défaut fonctionne"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "commerces", "nuit":"foyer"}, id_localisations={"travail":12,"foyer":1,"commerces":15})
    localisation_initiale = ex1.get_localisations().copy()
    ex1.quarantaine()
    assert ex1.get_localisations() == localisation_initiale
    assert ex1.get_time_localisation("journee") == "travail_12"
    assert ex1.get_time_localisation("soir") == "commerces_15"
    

def test_quarantaine_True():
    """Teste si la méthode quarantaine avec le paramètre True fonctionne"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "commerces", "nuit":"foyer"}, id_localisations={"travail":12,"foyer":1,"commerces":15})
    ex1.quarantaine(etat=True)
    assert ex1.get_time_localisation("journee") == "foyer_1"
    assert ex1.get_time_localisation("soir") == "foyer_1"
    assert ex1.get_time_localisation("nuit") == "foyer_1"

def test_quarantaine_localisation():
    """Teste si la méthode quarantaine avec la spécification d'un lieu fonctionne"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "commerces", "nuit":"foyer"}, id_localisations={"travail":12,"foyer":1,"commerces":15})
    ex1.quarantaine(localisation="travail")
    assert ex1.get_time_localisation("journee") == "foyer_1"
    assert ex1.get_time_localisation("soir") == "commerces_15"
    assert ex1.get_time_localisation("nuit") == "foyer_1"


def test_fin_quarantaine():
    """Teste si la méthode quarantaine avec le paramètre False permet de restaurer l'emploi du temps initial"""
    ex1 = Individu(18,"S","adulte",{"journee": "travail", "soir": "commerces", "nuit":"foyer"}, id_localisations={"travail":12,"foyer":1,"commerces":15})
    localisation_initiale = ex1.get_localisations().copy()

    # Quarantaine
    ex1.quarantaine(etat=True)
    assert ex1.get_time_localisation("journee") == "foyer_1"
    assert ex1.get_time_localisation("soir") == "foyer_1"
    assert ex1.get_time_localisation("nuit") == "foyer_1"

    # Fin de quarantaine
    ex1.quarantaine(etat=False)

    assert ex1.get_localisations() == localisation_initiale
