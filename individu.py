# from parametres import etat_cycle

class Individu :
    """
    La classe Individu qui a 3 attributs : 
    Individu(etat, age, localisation) pour innitier.

    Attributs :
    - id (int) = le numéro d'identité de l'individu qui permettra de le suivre dans le dataframe.
    - etat (str) =  la condition de l'individu S, I ou R,
    - age (str) = la catégorie d'age de l'invidus (enfant, adulte, vieux),
    - localisations (dict) = contient les localisation de l'individu à différents horraires généraliser journee et soir.

    Méthode :
    - obj.change_etat(etat:[]) pour changer l'etat de l'indivus.
    - obj.get_time_localisation(time:str)
    """

    def __init__(self, id:int, etat:str, age:str='adulte', localisations:dict={'journee':'travail', 'soir':'maison'}) :
        self.set_id(id)
        self.set_etat(etat)
        self.set_age(age)
        self.set_localisations(localisations)
        self.set_changement_autorise()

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

    def set_etat(self, etat:str):
        if etat in {'S', 'I', 'R'}:
            self.__etat = etat
        else :
            raise ValueError("Mauvaise valeur d'etat : S, I ou R.")

    def set_age(self, age:str):
        if age in {'enfant', 'adulte', 'vieux'}:
            self.__age = age
        else :
            raise ValueError("Age invalide: enfant, adulte, vieux")

    def set_localisations(self, localisations:dict):
        if localisations.keys() == {'journee', 'soir'}:
            self.__localisations = localisations
        else :
            raise ValueError("Localisation invalide: journee, soir")

    def set_changement_autorise(self):
        self.__changement_autorise = {'S':'I',
                                      'I':'R',
                                      'R':'S'}

    def set_id(self, id:int):
        self.__id = id

    def get_time_localisation(self, time:str):
        """Méthode qui permet de savoir ou se trouve cette individu à cette heure."""
        if time in self.get_localisations().keys():
            return self.get_localisations()[time]
        else :
            raise ValueError("Localisation invalide: journee, soir")
    
    def change_etat(self, etat:str):
        if self.get_changement_autorise()[self.get_etat()] == etat:
            self.set_etat(etat)
        else :
            raise ValueError("Changement d'etat non autorise: S -> I -> R -> S.")
