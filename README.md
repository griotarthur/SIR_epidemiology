# Création d'un modèle SIR d'épidémiologie
## Liens externes
- [**Réunions**](https://docs.google.com/document/d/1nt-ltPyRoZp920EfF1ZMp07TOaS8EwfZasWBFxTv-iI/edit?usp=sharing) 
- [**Gantt**](https://docs.google.com/spreadsheets/d/1gI4p-wyIKbUX9fJi0Y9vos0e0LvBxNgdA1CdX33eNV0/edit?usp=sharing)
- [**Rapport google doc**] (https://docs.google.com/document/d/19ps2doEOWJSeJTo43TVpjjQZj_ySPFvd9ecAXwhNerM/edit?usp=sharing)

## Organisation du répertoire

## Les classes
### Individu
#### Fichier : 
individu.py

#### Attributs :
- id (int), publique = le numéro d'identité de l'individu.
- etat (str), publique =  la condition de l'individu S, I ou R,
- age (['enfant', 'adulte', 'vieux'], publique = la catégorie d'age de l'invidus (enfant, adulte, vieux),
- localisations (dict), privée = contient les localisation de l'individu à différents horraires généraliser journee et soir.

#### Méthodes :
- obj.get_id() pour récupéré l'id de l'individu.
- obj.get_etat() pour récupéré l'état de l'individu.
- obj.get_age() pour récupéré l'age de l'individu.
- obj.change_etat(etat:['I', 'S', 'R]) pour changer l'etat d'un individu avec l'état donné.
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
