class Individu :
    """
    La classe Individu qui a 3 attributs : 
    - etat (str) =  la condition de l'individu S, I ou R,
    -  age = la catégorie d'age de l'invidus (enfant, adulte, vieux),
    - localisations (dict) = contient les localisation de l'individu à différents horraires généraliser journee et soir.
    """
    def __init__(self, etat:str, age:str, localisations:dict) :
        self.set_etat(etat)
        self.set_age(age)
        self.set_localisations(localisations)

    def get_etat(self):
        return self.__etat

    def get_age(self):
        return self.__age

    def get_localisation(self):
        return self.__localisation
    
    def get_localisation(self, time:str):
        return self.get_localisation()[time]

    def set_etat(self, etat:str):
        if etat in {'S', 'I', 'R'}:
            self.__etat = etat
        else :
            raise ValueError("Mauvaise valeur d'etat : S, I ou R.")

    def set_localisations(self, localisations:dict):
        self.__localisations = localisations

    def set_age(self, age:str):
        self.__age = age
