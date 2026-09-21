# API-ISS-Tracker
 
Petit script Python qui affiche en console la position actuelle de la Station spatiale internationale (ISS) et la liste des personnes actuellement à bord
 
Les données proviennent de l'API publique [Open Notify](http://open-notify.org/Open-Notify-API/)

## Sommaire
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Fonctionnement](#fonctionnement)
- [Notes](#notes)
- [Structure du projet](#structure-du-projet)
  
## Prérequis
 
- Python 3.14
- Un accès réseau
  
## Installation
 
```bash
# Créer et activer un environnement virtuel
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
 
# Installer les dépendances
pip install -r requirements.txt
```
## Utilisation
 
```bash
python main.py
```
 
Exemple de sortie :
 
```
---- International Space Station (ISS) Infos ----
 
Position on 2026-09-21 at 14:32:07:
 - Latitude : 12.3456
 - Longitude: -78.9012
 
Occupants aboard (7):
 - Astronaute 1
 - Astronaute 2
 - ...
```
 
## Fonctionnement
 
| Fonction | Rôle |
|---|---|
| `get_iss_position()` | Récupère latitude, longitude et horodatage de l'ISS (`iss-now.json`) |
| `get_iss_occupants()` | Récupère les personnes à bord de l'ISS (`astros.json`) |
| `show_iss_tracking_info()` | Affiche les deux informations en console |
 
- Les coordonnées sont converties en `float` 
- Chaque appel HTTP a un timeout de 15 secondes
- En cas d'erreur, l'exception est loguée via `logger.exception` 
  
## Notes
 
- L'API Open Notify n'est disponible qu'en **HTTP** (pas de HTTPS)
- Le niveau de log par défaut est `ERROR` et il se règle dans `main()` via `logging.basicConfig`
  
## Structure du projet
 
```
├── main.py
├── requirements.txt
└── README.md
```
## Licence
Projet effectué lors d'un exercice sur les fondamentaux des APIs
