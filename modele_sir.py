"""modele_sir.py : classe ModeleSIR.

Calcule et applique les changements d'état (S -> I -> R) à chaque étape.
Première version : tous les individus sont en contact (un seul lieu).

Dépendances :
- individu.Individu : get_etat() et change_etat(etat) (transitions S->I, I->R)
- parametres.ParametresSIR : attributs `taux_transmission` et
  `taux_retablissement` (entre 0 et 1) -- à confirmer avec Maelle
"""

import random

SUSCEPTIBLE = "S"
INFECTE = "I"
RETABLI = "R"


class ModeleSIR:
    """Modèle SIR stochastique à temps discret, population bien mélangée."""

    def __init__(self, individus, parametres, graine=None):
        self.individus = individus      # liste d'objets Individu
        self.parametres = parametres    # objet ParametresSIR
        self.rng = random.Random(graine)

    def compter(self):
        """Renvoie le nombre d'individus par catégorie : {'S':..,'I':..,'R':..}."""
        comptes = {SUSCEPTIBLE: 0, INFECTE: 0, RETABLI: 0}
        for ind in self.individus:
            comptes[ind.get_etat()] += 1
        return comptes

    def probabilite_infection(self, nb_infectes):
        """Probabilité qu'un susceptible soit infecté pendant une étape.

        Chaque infecté contacte le susceptible avec une probabilité
        taux_transmission / N ; contacts indépendants :
        p = 1 - (1 - beta / N) ** I
        """
        n = len(self.individus)
        if n == 0 or nb_infectes == 0:
            return 0.0
        beta = self.parametres.taux_transmission
        return 1.0 - (1.0 - beta / n) ** nb_infectes

    def etape(self):
        """Avance d'une étape (mise à jour synchrone : les décisions sont
        prises sur l'état du début d'étape, puis appliquées ensemble)."""
        nb_infectes = self.compter()[INFECTE]
        p_inf = self.probabilite_infection(nb_infectes)
        p_rec = self.parametres.taux_retablissement

        # 1) décider qui change d'état
        a_changer = []
        for ind in self.individus:
            etat = ind.get_etat()
            if etat == SUSCEPTIBLE and self.rng.random() < p_inf:
                a_changer.append((ind, INFECTE))
            elif etat == INFECTE and self.rng.random() < p_rec:
                a_changer.append((ind, RETABLI))

        # 2) appliquer (change_etat vérifie la transition autorisée)
        for ind, nouvel_etat in a_changer:
            ind.change_etat(nouvel_etat)

        return self.compter()