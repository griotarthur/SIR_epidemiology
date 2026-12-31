"""
Paramètres du modèle SEIR

Sources : Santé publique France, Grippenet

"""
from dataclasses import dataclass, field
from typing import Optional

@dataclass #appel post_init automatiquement
class ParametresSIR :

    ##PARAMETRER GENERAUX##

   # Population étudiée - 100 puis 1000 individus
    population: int = 1200

    # Nombre initial d'individus infectieux
    infectes_initiaux: int = 20 # A voir ?

    # Nombre initial d'individus rétablis
    retablis_initiaux: int = 0

    # Nombre initial de personnes exposées.
    exposes_initiaux: int = 0

    # ---

    # Nombre initial de personnes susceptibles.
    @property
    def succeptibles_initiaux(self):
        return self.population - self.infectes_initiaux - self.retablis_initiaux - self.exposes_initiaux

    ##GESTION DU TEMPS SIMULATION##

    # Pas de temps simulations (en jour ?)
    pas_temps: float = 1.0

    # Durée moyenne de contagiosité (jours)
    # Sources SPF : contagieux 24-48h avant les symptômes + jusqu'à 5-6 jours après
    # → Total ≈ 6 à 7 jours, valeur médiane retenue : 6.0
    duree_contagiosite: float = 6.0

    #---

    ## DUREE DE L'EPIDEMIE ##

    # Durée moyenne indicative d'une épidémie (semaines) - entre 9 à 11 semaines
    #Sources : Grippenet ~9 sem, SPF 10-11 sem, BEH 2024 & 2026 : 10 sem
    duree_epidemie_semaines: float = 10.0

    #---

    ## PARAMETRES EPIDEMIOLOGIQUES ##

    # Nombre de reproduction de base
    # Valeur indicative à calibrer selon la souche et la saison.
    #Sentinelles/BEH : R0 ≈ 1,3  (saisonnière), 1.5 à 1.7 pour forte épidemie type H1N1
    R0: float = 1.7

    # Taux de transmission
    taux_transmission: Optional[float] = field(init=False)

    # Taux de mortalité
    taux_mortalite: Optional[float] = field(init=False)

    # Taux de rétablissement
    taux_retablissement: Optional[float] = field(init=False)

    # Taux de guérison quotidien
    taux_guerison: Optional[float] = field(init=False, default=None)
    taux_fin_immunite: Optional[float] = field(init=False, default=None)
    
    # Taux d'incubation (passage E -> I)
    taux_incubation: Optional[float] = field(init=False)

    ## AGES (valeurs à vérifier) ##
    proportions_ages: dict = field(default_factory=lambda: {'enfant': 0.2, 'adulte': 0.6, 'vieux': 0.2})

    # Multiplicateur du taux de transmission (1.0 = neutre)
    facteurs_transmission_ages: dict = field(default_factory=lambda: {'enfant': 1.4, 'adulte': 1.0, 'vieux': 1.2})
    facteurs_mortalite_ages: dict = field(default_factory=lambda: {'enfant': 0.1, 'adulte': 0.8, 'vieux': 3.8})

    ## LIEUX (valeurs à vérifier) ##
    nb_lieux: dict = field(default_factory=lambda: {'foyer': 200, 'ecole': 4, 'travail': 6, 'commerces': 1})

    ## PREVENTIONS (0 / False = désactivée) ##
    couverture_vaccinale: float = 0.0
    efficacite_vaccin: float = 0.5      # à convenir
    proportion_masques: float = 0.0
    efficacite_masque: float = 0.3      # à convenir
    proba_isolement: float = 0.0
    fermeture_ecoles: bool = False
    lieux_fermes: tuple = ()

    #---

    ## PARAMETRES CLINIQUES ##

    # Incubation moyenne (jours)
    # Source SPF : 1-3 jours
    duree_incubation: float = 2.0

    # Durée moyennedes symptômes (jours)
    # Sources SPF : 5-10 jours
    duree_symptomes: float = 7.0
    duree_immunite: Optional[float] = None  # None : immunité durable

 #__________________________________________

    # Erreur levée si conditions suivantes non respectées :
    def __post_init__(self):

        if any(type(n) is not int for n in (self.population, self.infectes_initiaux,
                                             self.retablis_initiaux, self.exposes_initiaux)):
            raise ValueError("Les effectifs doivent être des entiers.")
        if self.population <= 0:
            raise ValueError("La population doit être positive.")

        if self.infectes_initiaux < 0:
            raise ValueError("Le nombre d'infectés doit être positif.")

        if self.retablis_initiaux < 0:
            raise ValueError("Le nombre de rétablis doit être positif.")

        if self.exposes_initiaux < 0:
            raise ValueError("Le nombre d’exposés doit être positif.")

        if self.infectes_initiaux + self.retablis_initiaux + self.exposes_initiaux > self.population:
            raise ValueError("Conditions initiales incompatibles.")

        if self.pas_temps <= 0:
            raise ValueError("Le pas de temps doit être positif.")

        if self.duree_contagiosite <= 0:
            raise ValueError("La durée de contagiosité doit être positive.")

        if self.duree_incubation <= 0:
            raise ValueError("La durée d'incubation doit être positive.")

        if self.duree_symptomes <= 0:
            raise ValueError("La durée des symptômes doit être positive.")

        if self.R0 < 0:
            raise ValueError("R0 doit être positif.")
        
        
        if self.duree_immunite is not None and self.duree_immunite <= 0:
            raise ValueError("La durée d'immunite doit être positive.")

        self.taux_fin_immunite = (1.0 / self.duree_immunite if self.duree_immunite is not None else 0.0)
        self.taux_incubation = 1.0 / self.duree_incubation

        for nom in ('couverture_vaccinale', 'efficacite_vaccin', 'proportion_masques',
                    'efficacite_masque', 'proba_isolement'):
            if not 0 <= getattr(self, nom) <= 1:
                raise ValueError(f"{nom} doit être entre 0 et 1.")

        if any(v < 0 for v in self.proportions_ages.values()) or set(self.proportions_ages) != {"enfant", "adulte", "vieux"}:
            raise ValueError("Proportions d’âges invalides.")
        if any(v < 0 for v in self.facteurs_transmission_ages.values()):
            raise ValueError("Les facteurs d’âges doivent être positifs.")
        if any(v < 0 for v in self.facteurs_mortalite_ages.values()):
            raise ValueError("Les facteurs d’âges doivent être positifs.")
        if abs(sum(self.proportions_ages.values()) - 1) > 1e-9:
            raise ValueError("La somme des proportions d'âges doit valoir 1.")

        if not {"foyer", "ecole", "travail"} <= self.nb_lieux.keys() or any(type(n) is not int or n < 1 for n in self.nb_lieux.values()):
            raise ValueError("Il faut au moins un lieu de chaque type.")


 
        # Taux de rétablissement : γ = 1 / durée contagiosité
        self.taux_retablissement = 1.0 / self.duree_contagiosite
        self.taux_guerison = self.taux_retablissement

        # Taux de mortalité mu
        probabilite_mortalite =  0.0025
        self.taux_mortalite = (probabilite_mortalite / (1 - probabilite_mortalite)* self.taux_guerison)

        # Taux de transmission : β = R0 × (γ+mu)
        self.taux_transmission = self.R0 * (self.taux_retablissement + self.taux_mortalite)



        # Les taux sont des risques par jour, convertis en probabilités à chaque pas.




"""Changement du nb d'individus potentiellement infecté en début, utilise une instance de la class ParametresSIR."""

class PopulationInitiale :
    def __init__(self, parametres: ParametresSIR,
                infectes_initiaux=None,
                retablis_initiaux=None):

        # Récupération des paramètres du modèle SIR
        self.population = parametres.population
        self.exposes_initiaux = parametres.exposes_initiaux

        # Possibilité de modifier les effectifs initiaux
        self.infectes_initiaux = (
            parametres.infectes_initiaux
            if infectes_initiaux is None
            else infectes_initiaux
        )

        self.retablis_initiaux = (
            parametres.retablis_initiaux
            if retablis_initiaux is None
            else retablis_initiaux
        )

        for valeur, nom in ((self.infectes_initiaux, "d'infectés"), (self.retablis_initiaux, "de rétablis")):
            if type(valeur) is not int:
                raise ValueError(f"Le nombre {nom} doit être un entier.")

        # Calcul du nombre initial de susceptibles
        self.nb_susceptibles_initiaux = (
            self.population
            - self.infectes_initiaux
            - self.retablis_initiaux
            - self.exposes_initiaux
        )

        # Vérification des effectifs
        if self.infectes_initiaux < 0 or self.retablis_initiaux < 0:
            raise ValueError("Les effectifs ne peuvent pas être négatifs.")

        if self.nb_susceptibles_initiaux < 0:
            raise ValueError("Les effectifs dépassent la population.")

        # Effectifs par âge (le reste de l'arrondi va aux adultes)
        self.effectifs_ages = {age: int(self.population * p)
                               for age, p in parametres.proportions_ages.items()}
        self.effectifs_ages['adulte'] += self.population - sum(self.effectifs_ages.values())

