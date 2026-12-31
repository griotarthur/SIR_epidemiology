"""Modèle SEIR stochastique avec déplacements horaires."""
import math
import random

SUSCEPTIBLE = "S"
EXPOSE = "E"
INFECTE = "I"
RETABLI = "R"


class ModeleSIR:
    """Nom historique du modèle SEIR à temps discret."""

    def __init__(self, individus, parametres, graine=None):
        self.individus = list(individus)
        self.parametres = parametres
        self.rng = random.Random(graine)
        self._temps = 0.0
        self._examines = set()
        self._isoles = set()
        self._foyers_enfants = {ind.get_id_localisations("foyer") for ind in self.individus
                                if ind.get_age() == "enfant"}

    def compter(self):
        comptes = dict.fromkeys(("S", "E", "I", "R", "D"), 0)
        for ind in self.individus:
            comptes[ind.get_etat()] += 1
        return comptes

    def probabilite_infection(self, nb_infectes, taille=None, duree=1.0, masque=False, facteur=1.0):
        """Risque sur une durée donnée dans un lieu de taille `taille`."""
        if taille is None:
            taille = len(self.individus)
        if taille == 0 or nb_infectes == 0:
            return 0.0
        reduction = 1 - getattr(self.parametres, "efficacite_masque", 0.0) if masque else 1.0
        risque = self.parametres.taux_transmission * nb_infectes / taille * duree * reduction * facteur
        return -math.expm1(-risque)

    def _lieu(self, ind, creneau):
        if ind in self._isoles:
            lieu = "foyer"
        else:
            lieu = ind.get_localisations()[creneau]
        fermes = set(getattr(self.parametres, "lieux_fermes", ()))
        if getattr(self.parametres, "fermeture_ecoles", False):
            fermes.add("ecole")
        if (getattr(self.parametres, "fermeture_ecoles", False)
                and ind.get_age() == "adulte"
                and ind.get_id_localisations("foyer") in self._foyers_enfants):
            lieu = "foyer"
        if lieu in fermes:
            lieu = "foyer"
        identifiant = ind.get_id_localisations(lieu)
        if identifiant is None:
            raise ValueError(f"Identifiant manquant pour le lieu {lieu}.")
        return (lieu, identifiant)

    def etape(self):
        """Avance de pas_temps jours, par sous-pas aux frontières horaires."""
        fin = self._temps + getattr(self.parametres, "pas_temps", 1.0)
        while self._temps < fin - 1e-12:
            heure = math.floor(self._temps * 24 + 1e-9)
            prochain = min(fin, (heure + 1) / 24)
            creneau = "journee" if 8 <= heure % 24 < 20 else "soir"
            self._sous_etape(creneau, prochain - self._temps)
            self._temps = prochain
        return self.compter()

    def _sous_etape(self, creneau, duree):
        p = self.parametres
        infectieux = {ind for ind in self.individus if ind.get_etat() == "I"}
        self._examines.intersection_update(infectieux)
        self._isoles.intersection_update(infectieux)
        for ind in self.individus:
            if ind in infectieux and ind not in self._examines:
                self._examines.add(ind)
                if self.rng.random() < getattr(p, "proba_isolement", 0.0):
                    self._isoles.add(ind)
        lieux = {}
        for ind in self.individus:
            lieux.setdefault(self._lieu(ind, creneau), []).append(ind)
        changements = []
        for groupe in lieux.values():
            # Un masque réduit aussi l'infectiosité de son porteur.
            efficacite = getattr(p, "efficacite_masque", 0.0)
            infectiosite = sum(1 - efficacite if ind.get_mask() else 1
                               for ind in groupe if ind in infectieux)
            for ind in groupe:
                etat = ind.get_etat()
                
                if etat == "S":
                    facteur = getattr(p, "facteurs_ages", {}).get(ind.get_age(), 1.0)
                    proba = self.probabilite_infection(infectiosite, len(groupe), duree,
                                                       ind.get_mask(), facteur)
                    suivant = "E"
                elif etat == "E":
                    proba = -math.expm1(-p.taux_incubation * duree)
                    suivant = "I"
                elif etat == "I":
                    proba = -math.expm1(-(p.taux_retablissement + p.taux_mortalite) * duree)
                    # suivant = "R"
                elif etat == "R" and getattr(p, "duree_immunite", None) is not None:
                    proba = -math.expm1(-duree / p.duree_immunite)
                    suivant = "S"
                else:
                    continue
                chance = self.rng.random()
                if chance < proba:
                    if etat == "I" and chance < -math.expm1(-p.taux_retablissement * duree):
                        suivant = "R"
                    elif etat == "I":
                        suivant = "D"
                    changements.append((ind, suivant))
                # elif etat == "I" and chance < -math.expm1(-p.taux_retablissement * duree):
                #     changements.append((ind, "R"))
                # elif etat == "I" and chance <  -math.expm1(-p.taux_retablissement * duree) + -math.expm1(-p.taux_mortalite * duree):
                #     changements.append((ind, "D"))
                                     
        for ind, suivant in changements:
            ind.change_etat(suivant)


ModeleSEIR = ModeleSIR


def construire_modele(parametres, graine=None):
    """Crée les ménages, les emplois du temps et les états initiaux."""
    from individuV5 import Individu
    from parametres import PopulationInitiale

    p = parametres
    rng = random.Random(graine)
    pop = PopulationInitiale(p)
    etats = (["S"] * pop.nb_susceptibles_initiaux + ["E"] * pop.exposes_initiaux
             + ["I"] * pop.infectes_initiaux + ["R"] * pop.retablis_initiaux)
    rng.shuffle(etats)
    individus = []
    famille = ["adulte", "adulte", "enfant", "enfant", "vieux", "vieux"]
    famille_size = len(famille)
    for i, etat in enumerate(etats):
        age = famille[i % famille_size]
        foyer = (i // famille_size) % p.nb_lieux["foyer"]
        journee = {"enfant": "ecole", "adulte": "travail", "vieux": "foyer"}[age]
        ids = {"foyer": foyer}
        if journee != "foyer":
            ids[journee] = rng.randrange(p.nb_lieux[journee])
        ind = Individu(i, etat, age, {"journee": journee, "soir": "foyer"},
                       mask=rng.random() < p.proportion_masques, id_localisations=ids)
        if rng.random() < p.couverture_vaccinale:
            ind.immunize({age: p.efficacite_vaccin}, rng)
        individus.append(ind)
    return ModeleSIR(individus, p, graine)
