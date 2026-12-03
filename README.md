# Création d'un modèle SIR d'épidémiologie

## Organisation du répertoire

## Les classes
### Individu
#### Fichier : 
individu.py

#### Attributs :
- id (int), publique = le numéro d'identité de l'individu qui permettra de le suivre dans le dataframe.
- etat (str), publique =  la condition de l'individu S, I ou R,
- age (['enfant', 'adulte', 'vieux'], publique = la catégorie d'age de l'invidus (enfant, adulte, vieux),
- localisations (dict), privée = contient les localisation de l'individu à différents horraires généraliser journee et soir.

#### Méthodes :
- obj.get_id() pour récupéré l'id de l'individu.
- obj.get_etat() pour récupéré l'état de l'individu.
- obj.get_age() pour récupéré l'age de l'individu.
- obj.change_etat(etat:['I', 'S', 'R]) pour changer l'etat de l'indivus d'un individu avec l'état donné.
- obj.get_time_localisation(time:['matin', 'soir']) pour récupéré la localisation de l'individus à cette heure (time).

### ParametresSIR
#### Fichier : 
parametres.py

#### Attributs :
#### Méthodes :

### PopulationInitiale
#### Fichier : 
parametres.py

#### Attributs :
#### Méthodes :

### ModelSIR
#### Fichier : 
modele_sir.py

#### Attributs :
#### Méthodes :

### Simulation
#### Fichier : 
simulation.py

#### Attributs :
#### Méthode :
