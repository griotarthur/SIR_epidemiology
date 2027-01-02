import individu
from modele_sir import ModeleSIR
from parametres import ParametresSIR, PopulationInitiale
from types import SimpleNamespace # Permet de créer un faux objet avec les deux variables nécessaires pour ModeleSIR
import math
import pytest


#############################################
#     Tests de la classe ModeleSIR      
#############################################

# Initialisation de la population

# Définition des paramètres
parametres = ParametresSIR(exposes_initiaux = 2)
population = PopulationInitiale(parametres, infectes_initiaux = 20, retablis_initiaux = 5)

# Création de la liste de 1200 individus, 20 infectés, 5 rétablis, 2 exposes et 1173 susceptibles
def obtenir_age(j,effectif):
    if j < effectif/3:
        return "enfant"
    elif j <2*effectif/3:
        return "adulte"
    else:
        return "vieux"

def obtenir_localisations(age):
    if age == "enfant":
        journee = "ecole"
        soir = "commerces"

    elif age == "adulte":
        journee = "travail"
        soir = "commerces"

    else : 
        journee = "commerces"
        soir = "foyer"

    return {"nuit":"foyer", "journee":journee, "soir":soir}

effectifs = {"S" : population.nb_susceptibles_initiaux, "E":population.exposes_initiaux, "I": population.infectes_initiaux, "R": population.retablis_initiaux, "D":0}
individus = []
identifiant = 0
id_localisations = {"foyer":0,"ecole":0,"commerces":0,"travail":0}

for etat, effectif in effectifs.items():
    for j in range(effectif):
        age = obtenir_age(j,effectif)
        localisations = obtenir_localisations(age)
        ind = individu.Individu(identifiant,etat,age,localisations=localisations, id_localisations=id_localisations)
        individus.append(ind)
        identifiant += 1

modele1 = ModeleSIR(individus, parametres)


############# Tests de la classe ModeleSIR #####################

def test_compter():
    """Teste si la méthode compter fonctionne"""
    compte = modele1.compter()
    assert isinstance(compte, dict)
    assert set(compte.keys()) == {'S',"E", 'I', 'R', 'D'}
    assert modele1.compter() == {'S': 1173,"E":2, 'I': 20, 'R': 5, 'D':0}

def test_compter_vide():
    """Teste si la méthode compter fonctionne lorsque la population est vide"""
    modele_vide = ModeleSIR(individus=[], parametres=parametres)
    assert modele_vide.compter() == {'S': 0,"E":0, 'I': 0, 'R': 0, 'D':0}

def test_compter_deces():
    """Teste si la méthode compter comptabilise bien le nombre de décès"""
    individus_infectes = [individu.Individu(0,"I",localisations={"journee": "foyer", "soir": "foyer"},id_localisations={"foyer": 0})] 
    parametres2 = SimpleNamespace(taux_transmission=0.0, taux_retablissement = 0.0,taux_mortalite=1.0,taux_incubation=0.0) 
    modele = ModeleSIR(individus_infectes, parametres2,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":0,"R":0,"E":0,"D":1}

def test_probabilite_infection():
    """Teste si la méthode probabilite_infection fonctionne"""
    taille = len(modele1.individus)
    nb_infectes = 20
    probabilite = -math.expm1(-parametres.taux_transmission*(nb_infectes/taille))
    assert modele1.probabilite_infection(nb_infectes) == probabilite

    # Si le nombre d'infecté est de 0
    assert modele1.probabilite_infection(0) == 0.0

    # Si la population est vide
    modele2 = ModeleSIR([], parametres)
    assert modele2.probabilite_infection(20) == 0.0

    # Si port du masque
    probabilite = -math.expm1(-(parametres.taux_transmission*(20/1200)*(1-parametres.efficacite_masque)))
    assert modele1.probabilite_infection(20, masque=True) == probabilite

    # Enfant
    probabilite = -math.expm1(-(parametres.taux_transmission*(20/1200)*parametres.facteurs_transmission_ages["enfant"]))
    assert modele1.probabilite_infection(20, facteur=parametres.facteurs_transmission_ages["enfant"]) == probabilite
    
    # Vieux
    probabilite = -math.expm1(-(parametres.taux_transmission*(20/1200)*parametres.facteurs_transmission_ages["vieux"]))
    assert modele1.probabilite_infection(20, facteur=parametres.facteurs_transmission_ages["vieux"]) == probabilite

def test_population_constante():
    """Teste si la population totale reste constante après application de la méthode etape"""
    for _ in range(10):
        modele1.etape()
    nb_total = modele1.compter()["S"] + modele1.compter()["I"] + modele1.compter()["E"] + modele1.compter()["R"] + modele1.compter()["D"]
    assert nb_total == 1200

def test_reproductibilite():
    """Teste si les résultats sont reproductibles sur deux populations identiques avec des paramètres identiques lorsque l'on fixe la graine"""
    parametres4 = SimpleNamespace(taux_transmission=1.0, taux_retablissement = 0.0,taux_mortalite=0.0,taux_incubation=0.0)

    individus1 = [individu.Individu(i,"S" if i < 8 else "I") for i in range(10)]
    individus2 = [individu.Individu(i,"S" if i < 8 else "I") for i in range(10)]
    
    modele3 = ModeleSIR(individus1, parametres4, graine=123)
    modele4 = ModeleSIR(individus2, parametres4, graine=123)

    etape1 = modele3.etape()
    etape2 = modele4.etape()

    assert etape1 == etape2

def test_pas_temps():
    """Teste si le temps évolue selon le pas de temps"""
    individu1 = [individu.Individu(0,"I","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15})]
    parametres = ParametresSIR()
    modele = ModeleSIR(individu1,parametres,graine=123)
    assert modele._temps == 0.0

    modele.etape()
    assert modele._temps == 1.0

    modele.etape()
    assert modele._temps == 2.0

########### Tests les changement d'état #############

# S -> E
def test_exposition():
    """Teste si la méthode etape effectue bien le changement vers l'état exposé"""
    individus_infectes = [individu.Individu(0,"S",localisations={"journee": "foyer", "soir": "foyer"},
            id_localisations={"foyer": 0}),individu.Individu(1,"I",localisations={"journee": "foyer", "soir": "foyer"},
            id_localisations={"foyer": 0})]
    
    parametres2 = SimpleNamespace(taux_transmission=1.0, taux_retablissement = 0.0,taux_mortalite=0.0,taux_incubation=0.0) 
    modele = ModeleSIR(individus_infectes, parametres2,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":1,"R":0,"E":1,"D":0}

# E -> I
def test_infection():
    """Teste si la méthode etape effectue bien le changement vers l'état infecté"""
    individus_exposes = [individu.Individu(0,"E",localisations={"journee": "foyer", "soir": "foyer"},
            id_localisations={"foyer": 0}),individu.Individu(1,"E",localisations={"journee": "foyer", "soir": "foyer"},
            id_localisations={"foyer": 0})]
    
    parametres2 = SimpleNamespace(taux_transmission=0.0, taux_retablissement = 0.0,taux_mortalite=0.0,taux_incubation=1.0) 
    modele = ModeleSIR(individus_exposes, parametres2,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":2,"R":0,"E":0,"D":0}

# I -> R
def test_guerison():
    """Teste si la méthode etape effectue bien le changement vers l'état guéri"""
    individus_infectes = [individu.Individu(0,"I"),individu.Individu(1,"I")]
    
    parametres3 = SimpleNamespace(taux_transmission=0.3, taux_retablissement = 1.0,taux_mortalite=0.0,taux_incubation=0.0)
    modele = ModeleSIR(individus_infectes, parametres3,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":0,"R":2,"E":0,"D":0}

# I -> D
def test_decede():
    """Teste si la méthode etape effectue bien le changement vers l'état D"""
    individus_infectes = [individu.Individu(0,"I"),individu.Individu(1,"I")]
    
    parametres3 = SimpleNamespace(taux_transmission=0.0, taux_retablissement = 0.0,taux_mortalite=1.0,taux_incubation=0.0)
    modele = ModeleSIR(individus_infectes, parametres3,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":0,"I":0,"R":0,"E":0,"D":2}

# R -> S
def test_fin_immunite():
    """Teste si la méthode etape effectue bien le changement de l'état remis à l'état susceptible"""
    individus_infectes = [individu.Individu(0,"R"),individu.Individu(1,"R")]
    
    parametres3 = SimpleNamespace(taux_transmission=0.0, taux_retablissement = 0.0,taux_mortalite=0.0,taux_incubation=0.0, taux_fin_immunite = 1.0, duree_immunite = 1.0)
    modele = ModeleSIR(individus_infectes, parametres3,graine=123)
    resultat = modele.etape()
    assert resultat == {"S":2,"I":0,"R":0,"E":0,"D":0}

########### Tests du lieu #############

def test_lieu_journee():
    """Teste si les individus sont affectés au lieu mentionné dans leur emploi du temps la journée selon leur tranche d'age"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":0,"travail":0}), individu.Individu(1,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":15,"ecole":15,"commerces":15,"travail":15}),individu.Individu(2,"S","vieux",localisations=obtenir_localisations("vieux"),id_localisations={"foyer":7,"ecole":7,"commerces":7,"travail":7})]
    modele = ModeleSIR(individus, parametres)
    assert modele._lieu(individus[0],"journee") == ("ecole",0)
    assert modele._lieu(individus[1],"journee") == ("travail",15)
    assert modele._lieu(individus[2],"journee") == ("commerces",7)

def test_lieu_soir():
    """Teste si les individus sont affectés au lieu mentionné dans leur emploi du temps le soir selon leur tranche d'age"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":0,"travail":0}), individu.Individu(1,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":15,"ecole":15,"commerces":15,"travail":15}),individu.Individu(2,"S","vieux",localisations=obtenir_localisations("vieux"),id_localisations={"foyer":7,"ecole":7,"commerces":7,"travail":7})]
    modele = ModeleSIR(individus, parametres)
    assert modele._lieu(individus[0],"soir") == ("commerces",0)
    assert modele._lieu(individus[1],"soir") == ("commerces",15)
    assert modele._lieu(individus[2],"soir") == ("foyer",7)

def test_lieu_individu_isole():
    """Teste si lorsqu'un individu est isolé, il reste dans son foyer"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":0,"travail":0}), individu.Individu(1,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":15,"ecole":15,"commerces":15,"travail":15}),individu.Individu(2,"S","vieux",localisations=obtenir_localisations("vieux"),id_localisations={"foyer":7,"ecole":7,"commerces":7,"travail":7})]
    modele = ModeleSIR(individus, parametres)
    modele._isoles.add(individus[1])
    assert modele._lieu(individus[0],"journee") == ("ecole",0)
    assert modele._lieu(individus[1],"journee") == ("foyer",15)
    assert modele._lieu(individus[2],"journee") == ("commerces",7)

def test_lieu_identifiant_manquant():
    """Teste si une erreur est retournée lorsque l'identifiant d'un lieu est manquant"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_foyer=0,id_ecole=0,id_travail=0)]
    parametres = ParametresSIR(exposes_initiaux = 2)
    modele = ModeleSIR(individus, parametres)
    with pytest.raises(ValueError, match = "Identifiant manquant pour le lieu commerces."):
        modele._lieu(individus[0],"soir")

########### Tests des mesures de prévention #############

def test_fermeture_ecole():
    """Teste si lorsque les écoles sont fermées, les enfants et les adultes de leur foyer restent dans leur foyer"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":0,"travail":0}),individu.Individu(4,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}), individu.Individu(1,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":15,"ecole":15,"commerces":15,"travail":15}),individu.Individu(2,"S","vieux",localisations=obtenir_localisations("vieux"),id_localisations={"foyer":7,"ecole":7,"commerces":7,"travail":7})]
    parametres = ParametresSIR(exposes_initiaux = 2,fermeture_ecoles=True)
    modele = ModeleSIR(individus, parametres)
    assert modele._lieu(individus[0],"journee") == ("foyer",0)
    assert modele._lieu(individus[1],"journee") == ("foyer",0)
    assert modele._lieu(individus[2],"journee") == ("travail",15)
    assert modele._lieu(individus[3],"journee") == ("commerces",7)

def test_lieu_ferme():
    """Teste si lorsqu'un lieu est fermé, les individus restent dans leur foyer"""
    individus = [individu.Individu(0,"S","enfant",localisations=obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":0}),individu.Individu(4,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}), individu.Individu(1,"S","adulte",localisations=obtenir_localisations("adulte"),id_localisations={"foyer":7,"ecole":7,"commerces":7,"travail":7}),individu.Individu(2,"S","vieux",localisations=obtenir_localisations("vieux"),id_localisations={"foyer":7,"ecole":7,"commerces":15,"travail":7})]
    parametres.lieux_fermes += ("commerces",)
    modele = ModeleSIR(individus, parametres)
    assert modele._lieu(individus[0],"soir") == ("foyer",0)
    assert modele._lieu(individus[1],"journee") == ("travail",15)
    assert modele._lieu(individus[2],"soir") == ("foyer",7)
    assert modele._lieu(individus[3],"journee") == ("foyer",7)

def test_isolement_infecte():
    """Teste si lorsqu'un individu est infecté, il reste dans son foyer"""
    individu1 = individu.Individu(0,"I","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15})
    parametres = ParametresSIR(proba_isolement=1.0)
    parametres.taux_mortalite = 0.0
    parametres.taux_retablissement = 0.0
    modele = ModeleSIR([individu1],parametres,graine=123)
    modele.etape()
    assert individu1 in modele._isoles
    assert modele._lieu(individu1,"journee") == ("foyer",0)

def test_masque_transmission():
    """Teste si le port du masque diminue la probabilité d'infection"""
    proba_masque = modele1.probabilite_infection(100,taille=1000,facteur=parametres.facteurs_transmission_ages["adulte"],masque=True)
    proba_sans_masque = modele1.probabilite_infection(100,taille=1000,facteur=parametres.facteurs_transmission_ages["adulte"])
        
    assert proba_masque < proba_sans_masque 

def test_infectiosite_masque():
    """Teste si le port du masque par un individu infecté modifie la transmission de l'infection"""
    parametres = ParametresSIR(efficacite_masque=1.0, proba_isolement=0.0, R0=1000.0)
    individus_sans_masques = [individu.Individu(0,"I","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}),individu.Individu(1,"S","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15})]
    modele_sans_masque = ModeleSIR(individus_sans_masques,parametres,graine=123)
    resultat_sans_masque = modele_sans_masque.etape()
    individus_avec_masques = [individu.Individu(0,"I","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15},mask=True),individu.Individu(1,"S","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15})]
    modele_avec_masque = ModeleSIR(individus_avec_masques,parametres,graine=123)
    resultat_avec_masque = modele_avec_masque.etape()
    assert resultat_avec_masque["E"] < resultat_sans_masque["E"]

########### Tests de l'influence de l'age #############

def test_facteur_age():
    """Teste si le facteur age modifie la probabilité d'infection"""
    proba_enfant = modele1.probabilite_infection(100,taille=1000,facteur=parametres.facteurs_transmission_ages["enfant"])
    proba_adulte = modele1.probabilite_infection(100,taille=1000,facteur=parametres.facteurs_transmission_ages["adulte"])
    proba_vieux = modele1.probabilite_infection(100,taille=1000,facteur=parametres.facteurs_transmission_ages["vieux"])
    assert proba_enfant != proba_adulte != proba_vieux


def test_mortalite_age():
    """Teste si la mortalité augmente avec l'age"""
    parametres = ParametresSIR(proba_isolement=0.0, R0=0.0)
    parametres.taux_mortalite = 1.0
    parametres.taux_retablissement = 0.0
    parametres.taux_guerison = 0.0
    individus_enfant = [individu.Individu(i,"I","enfant",localisations= obtenir_localisations("enfant"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}) for i in range(1000)]
    individus_adulte = [individu.Individu(i,"I","adulte",localisations= obtenir_localisations("adulte"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}) for i in range(1000)]
    individus_vieux = [individu.Individu(i,"I","vieux",localisations= obtenir_localisations("vieux"),id_localisations={"foyer":0,"ecole":0,"commerces":15,"travail":15}) for i in range(1000)]

    modele_enfant = ModeleSIR(individus_enfant,parametres,graine=123)
    modele_adulte = ModeleSIR(individus_adulte,parametres,graine=123)
    modele_vieux = ModeleSIR(individus_vieux,parametres,graine=123)

    
    assert modele_enfant.etape()["D"] < modele_adulte.etape()["D"] < modele_vieux.etape()["D"]

