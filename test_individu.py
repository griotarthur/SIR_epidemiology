import individu
import pytest

# Tests de la classe Individu

def test_getter():
    """Test si les assesseurs fonctionnent"""
    ex1 = individu.Individu(18,"S","adulte",{"journee":"travail", "soir":"maison"})
    assert ex1.get_id() == 18
    assert ex1.get_etat() == "S"
    assert ex1.get_age() == "adulte"
    assert ex1.get_localisations() == {"journee":"travail", "soir":"maison"}

def test_get_time_localisations():
    """Test de la méthode get_time_localisations qui renvoit la position en fonction du moment de la journée"""
    ex1 = individu.Individu(18,"S","adulte",{"journee":"travail", "soir":"maison"})
    assert ex1.get_time_localisation("journee") == "travail"
    assert ex1.get_time_localisation("soir") == "maison"

def test_setter():
    """Test si les mutateurs fonctionnent"""
    ex1 = individu.Individu(18,"S","adulte",{"journee":"travail", "soir":"maison"})
    ex1.set_id(19)
    assert ex1.get_id() == 19

    ex1.set_age("enfant")
    assert ex1.get_age() == "enfant"

    ex1.set_etat("I")
    assert ex1.get_etat() == "I"

    ex1.set_localisations({"journee":"ecole", "soir":"maison"})
    assert ex1.get_localisations() == {"journee":"ecole", "soir":"maison"}

def test_age_invalide():
    """Test si la méthode retourne bien une erreur lorsque l'age est invalide"""
    ex1 = individu.Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Age invalide: enfant, adulte, vieux"):
        ex1.set_age("bebe")

def test_localisation_invalide():
    """Test si la méthode retourne bien une erreur lorsque la localisation est invalide"""
    ex1 = individu.Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Localisation invalide: journee, soir"):
        ex1.get_time_localisation("nuit")

def test_changement_etat_autorise():
    """Test si la méthode change_etat fonctionne"""
    ex1 = individu.Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})

    # S -> I 
    ex1.change_etat("I")
    assert ex1.get_etat() == "I"

    # I -> R
    ex1.change_etat("R")
    assert ex1.get_etat() == "R"

    # R -> S
    ex1.change_etat("S")
    assert ex1.get_etat() == "S"

def test_changement_etat_non_autorise():
    """Test si la méthode change_etat retourne bien une erreur lorsque le changement n'est pas autorisé"""
    ex1 = individu.Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match = "Changement d'etat non autorise: S -> I -> R -> S."):
        ex1.change_etat("R")

def test_etat_invalide():
    """Test si la méthode retourne bien une erreur lorsque l'état est invalide"""
    ex1 = individu.Individu(18,"S","adulte",{"journee": "travail", "soir": "maison"})
    with pytest.raises(ValueError, match="Mauvaise valeur d'etat : S, I ou R."):
        ex1.set_etat("M")

def test_defaut():
    """Test les paramètres par défaut"""
    ex2 = individu.Individu(20,"S")

    assert ex2.get_age() == "adulte"

    assert ex2.get_localisations() == {"journee":"travail", "soir":"maison"}