# from parametres import etat_cycle
import random

class Individu :
    """
    La classe Individu qui a 5 attributs : 
    Individu(id, id_foyer, etat, age, localisation) pour innitier.

    Attributs :
    - id (int) = le numéro d'identité de l'individu qui permettra de le suivre dans le dataframe.
    - id_localisations(dict) = les identifiants des localisations que l'individu visite sous forme d'un interger, ex {lieux : int_id}
        - optionellemnt, à la place de donner le dictionnaire en entier il est possible de donner les int_id de façon individuel avec :
            - id_foyer (int)
            - id_travail (int)
            - id_commerces (int)
            - id-ecole (int)
    - etat (str) =  la condition de l'individu S, E, I ou R,
    - age (str) = la catégorie d'age de l'invidus (enfant, adulte, vieux),
    - localisations (dict) = contient les localisation de l'individu à différents horraires généraliser, les lieux peuvent-être : foyer, travail, commerces et ecole.

    Méthode a utilisé:
    - obj.get_id() pour récupéré l'id de l'individu.
    - obj.get_etat() pour récupéré l'état (SEIR) de l'individu.
    - obj.get_age() pour récupéré l'âge de l'individu (enfant, adulte et vieux).
    - obj.get_id_localisations(localisation) pour récupéré l'id du lieux associé à l'individus, None si aucune id.
    - obj.change_etat(etat:['S', 'E', 'I', 'R']) pour changer l'etat de l'indivus.
    - obj.get_time_localisation(time:str) : pour récupéré l'id entière "lieux_id" (ex:foyer_122) sous forme de string du lieux associé à l'individus, ValueError si manquante.
    - obj.immunize(filte:dict) qui vaccine l'individu S le rendant résistant (R), avec une chance correspondant aux taux donné pour son âge dans le filtre. 
                                ex: filtre = {"enfant": 0.5, "adulte":0.2}, aura 50% de chance de vacciné un individu enfant S. 
    - obj.quarantaine(etat:bool=None, lieux:str=None) Change l'emploi du temps de l'individu en fonction de si il est en quarantaine ou non.
        Si un etat (bool) est donnée :
                    - True = change toutes les localisations de l'emploi du temps avec 'foyer',
                    - False = rend à l'individus spn emploi du temps d'origine enrefistré dans l'attribut true_localisations,
        Sinon et un lieux est donnée :
        - lieux (str) = remplace le lieux dans l'emploi du temps par 'foyer'.
    """

    def __init__(self, id:int, etat:str, age:str="adulte", localisations:dict=None, mask:bool=False, 
                 id_foyer:int = None, id_travail:int =None, id_commerces:int = None, id_ecole:int =None,
                 id_localisations:dict = None) :
        if localisations is None:
            localisations = {"journee": "foyer", "soir": "foyer"}
            if id_foyer is None:
                id_foyer = id
        self.set_id(id)
        self.set_etat(etat)
        self.set_age(age)
        self.set_localisations(localisations)
        self.__true_localisations = localisations.copy()
        if id_localisations == None :
            self.__id_localisations = {"foyer" : id_foyer,
                                    "travail" : id_travail,
                                    "commerces" : id_commerces,
                                    "ecole" : id_ecole}
        else :
            self.__id_localisations = id_localisations
        self.set_changement_autorise()
        self.set_mask(mask)

    def get_etat(self):
        return self.__etat

    def get_age(self):
        return self.__age

    def get_localisations(self):
        return self.__localisations

    def get_changement_autorise(self):
        return self.__changement_autorise

    def get_id(self):
        return self.__id

    def get_id_localisations(self, localisation:str):
        """Méthode qui permet de connaitre les lieux d'habitation de l'individu."""
        if localisation in self.__id_localisations.keys():
            return self.__id_localisations[localisation]
        else : 
            raise ValueError(f"Le lieux : {localisation}, n'a pas été définit dans le dictionnaire de localisations à l'inititation ({self.__id_localisations.keys()}).")

    def get_mask(self):
        """Donne True si l'individu porte un masque sinon False."""
        return self.__mask

    def set_mask(self, port=bool):
        if type(port) == bool:
            self.__mask = port
        else:
            raise ValueError("Le port du masque doit être un booléen : True ou False.")
        
    def set_etat(self, etat:str):
        if etat in {'S', 'E', 'I', 'R'}:
            self.__etat = etat
        elif etat == 'D':
            self.__etat = etat
            # self.quarantaine(etat=True)
            # self.__true_localisations = self.get_localisations().copy()
        else :
            raise ValueError("Mauvaise valeur d'etat : S, E, I ou R.")

    def set_age(self, age:str):
        if age in {'enfant', 'adulte', 'vieux'}:
            self.__age = age
        else :
            raise ValueError("L'âge doit être : enfant, adulte oyu vieux.")

    def set_localisations(self, localisations:dict):
        self.__localisations = localisations.copy()

    def set_changement_autorise(self):
        self.__changement_autorise = {'S':'E',
                                      'E':'I',
                                      'I':['D','R'],
                                      'R':'S'}

    def set_id(self, id:int):
        self.__id = id

    def get_time_localisation(self, time:str):
        """Méthode qui permet de savoir ou se trouve cette individu à cette heure."""
        if time in self.get_localisations().keys():
            lieux = self.get_localisations()[time] 
            int_id = self.get_id_localisations(self.get_localisations()[time])
            if int_id != None:
                return lieux + "_" + str(int_id)
            else :
                raise ValueError(f"int_id = None, l'id du lieux n'a pas été donnée lors de l'initialisation.")
        else :
            raise ValueError(f"Localisation invalide: {self.get_localisations().keys()}")
    
    def change_etat(self, etat:str):
        if etat in self.get_changement_autorise()[self.get_etat()]:
            self.set_etat(etat)
        else :
            raise ValueError(f"Changement d'etat de {self.get_etat()} vers {etat} non autorise: S -> E -> I -> R -> S.")

    def immunize(self, filtre:dict, rng=None):
        """Vaccine l'individus si il est S et le filtre l'autorsie, le rendant résistant R.
        Parametres
        ----------
            filtre (dict) : spécifie le taux de vaccination des individu d'un certain âge. Si un âge n'est pas décrit il ne sera pas vacciné.
            """
        age = self.get_age() 
        if self.get_etat() == "S" and age in filtre.keys():
            if (rng or random).random() < filtre[age] :
                self.set_etat("R")

    def quarantaine(self, etat:bool = None, localisation:str = None):
        """Change l'emploi du temps de l'individu en fonction de si il est en quarantaine ou non.
        - True = change toutes les localisations de l'emploi du temps avec 'foyer',
        - False = rend à l'individus spn emploi du temps d'origine enrefistré dans l'attribut true_localisations,
        - lieux (str) = remplace le lieux dans l'emploi du temps par 'foyer'."""
        new_localisations = self.get_localisations().copy()
        if etat != None : 
            if etat : #  Quarantine = True
                for time in self.get_localisations().keys():
                    new_localisations[time] = 'foyer'
                self.set_localisations(new_localisations)   

            else : #  Quarantine = False
                self.set_localisations(self.__true_localisations.copy())

        elif localisation != None :
            for time, lieux in self.get_localisations().items():
                if lieux == localisation :
                    new_localisations[time] = 'foyer'
            self.set_localisations(new_localisations)


