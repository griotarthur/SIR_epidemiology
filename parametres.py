"""
Paramètre du modèle SIR

Sources : Santé publique France, Grippenet

"""
from dataclasses import dataclass, field
from typing import Optional

@dataclass #appel post_init automatiquement
class ParametresSIR :

    ##PARAMETRER GENERAUX##

   # Population étudiée (ensemble population France )
    population: int = 68_000_000

    # Nombre initial d'individus infectieux
    infectes_initiaux: int = 100

    # Nombre initial d'individus rétablis
    retablis_initiaux: int = 0

    # Nombre initial de personnes susceptibles.
    succeptibles_initiaux = ( population - infectes_initiaux - retablis_initiaux)

    # ---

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
    R0: float = 1.3

    # Taux de transmission
    taux_transmission: Optional[float] = field(init=False)

    # Taux de rétablissement
    taux_retablissement: Optional[float] = field(init=False)

    # Taux de guérison quotidien
    taux_guerison: Optional[float] = field(init=False)

    #---

    ## PARAMETRES CLINIQUES ##

    # Incubation moyenne (jours)
    # Source SPF : 1-3 jours
    duree_incubation: float = 2.0

    # Durée moyennedes symptômes (jours)
    # Sources SPF : 5-10 jours
    duree_symptomes: float = 7.0

 #__________________________________________

    # Erreur levée si conditions suivantes non respectées :
    def __post_init__(self):

        if self.population <= 0:
            raise ValueError("La population doit être positive.")

        if self.infectes_initiaux < 0:
            raise ValueError("Le nombre d'infectés doit être positif.")

        if self.retablis_initiaux < 0:
            raise ValueError("Le nombre de rétablis doit être positif.")

        if self.infectes_initiaux + self.retablis_initiaux > self.population:
            raise ValueError("Conditions initiales incompatibles.")

        if self.pas_temps <= 0:
            raise ValueError("Le pas de temps doit être positif.")

        if self.duree_contagiosite <= 0:
            raise ValueError("La durée de contagiosité doit être positive.")

        if self.duree_incubation <= 0:
            raise ValueError("La durée d'incubation doit être positive.")

        if self.duree_symptomes <= 0:
            raise ValueError("La durée des symptômes doit être positive.")

        if self.R0 <= 0:
            raise ValueError("R0 doit être positif.")


 
        # Taux de rétablissement : γ = 1 / durée contagiosité
        self.taux_retablissement = 1.0 / self.duree_contagiosite

        # Taux de transmission : β = R0 × γ
        self.taux_transmission = self.nombre_reproduction_base * self.taux_retablissement




"""Changement du nb d'individus potentiellement infecté en début, utilise une instance de la class ParametresSIR."""

class PopulationInitiale :
    def __init__(self, parametres: ParametresSIR,
                infectes_initiaux=None,
                retablis_initiaux=None):

        # Récupération des paramètres du modèle SIR
        self.population = parametres.population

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

        # Calcul du nombre initial de susceptibles
        self.nb_susceptibles_initiaux = (
            self.population
            - self.infectes_initiaux
            - self.retablis_initiaux
        )

        # Vérification des effectifs
        if self.infectes_initiaux < 0 or self.retablis_initiaux < 0:
            raise ValueError("Les effectifs ne peuvent pas être négatifs.")

        if self.nb_susceptibles_initiaux < 0:
            raise ValueError("Les effectifs dépassent la population.")

