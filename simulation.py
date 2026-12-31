
class Simulation:
    """
    Classe permettant de lancer et de suivre une simulation SEIR.

    Attributs :
    - modele : instance de la classe ModeleSIR
    - historique : dictionnaire contenant les effectifs S, E, I et R
      à chaque étape.
    - population_totale : nombre initial d'individus.
    """


    def __init__(self, modele):
        self.modele = modele # objet ModeleSIR
        self.population_totale = len(modele.individus)
        self.historique = {'S': [], 'E': [], 'I': [], 'R': [], 'D':[]} # Effectifs par classe au cours du temps
        self.enregistrer_etat() # Enregistrement de l'étape 0


    def enregistrer_etat(self):
        """
        Compte et enregistre les individus dans chaque état.
        Vérifie que la population totale reste constante.
        """
        comptes = self.modele.compter()

        total = sum(comptes.values())

        if total != self.population_totale:
            raise ValueError("La taille de la population n'est plus la même.")

        self.historique['S'].append(comptes['S'])
        self.historique['E'].append(comptes['E'])
        self.historique['I'].append(comptes['I'])
        self.historique['R'].append(comptes['R'])
        self.historique['D'].append(comptes['D'])


    def lancer_simulation(self, nb_etapes):
        """
        Fait évoluer le modèle pendant un nombre donné d'étapes.
        
        A chaque étape le modèle évolue, les effectifs S, E, I, R, D
        sont compté et enregistrés.
        
        Renvoie l'historique des évolution du modèle.
        """
        if not isinstance(nb_etapes, int) or isinstance(nb_etapes, bool) or nb_etapes < 0:
            raise ValueError("nb_etapes : (int) >= 0")

        for _ in range(nb_etapes):
            self.modele.etape()
            self.enregistrer_etat()

        return self.historique


    def afficher_resultats(self, k=None, output=None):
        """
        Evolution de la répartition des classes S, E, I, R dans le temps
        """

        import matplotlib.pyplot as plt
        fig, axs = plt.subplots(nrows=2)
        axs[0].stackplot(
            [i * self.modele.parametres.pas_temps for i in range(len(self.historique['S']))],
            self.historique['I'],
            self.historique['E'],
            self.historique['S'],
            self.historique['R'],
            self.historique['D'],
            colors=['red', "#fb9701", "#fdd90b", 'green', 'black'],
            labels=['Infectieux', 'Exposé', 'Sensible', 'Rétabli', 'Mort']
        )
        axs[0].set_xlabel('Temps en jour')
        axs[0].set_ylabel("Nombre d'individus")
        axs[0].set_title("Évolution de l'épidémie - Modèle SEIR")
        axs[0].legend(loc='center left', bbox_to_anchor=(1, 0.5))

        axs[1].stackplot(
            [i * self.modele.parametres.pas_temps for i in range(len(self.historique['S']))],
            self.historique['I'],
            self.historique['E'],
            self.historique['D'],
            colors=['red', "#fb9701", 'black'],
            labels=['Infectieux', 'Exposé', 'Mort']
        )
        axs[1].set_xlabel('Temps en jour')
        axs[1].set_ylabel("Nombre d'individus")
        axs[1].set_title("Évolution de l'épidémie - zoom sur individus affectés")
        axs[1].legend(loc='center left', bbox_to_anchor=(1, 0.5))

        plt.tight_layout()
        if output is not None:
            fig.savefig(output, dpi=300)
        plt.show()
