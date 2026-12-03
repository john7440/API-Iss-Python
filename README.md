# API ISS Tracker

Script Python qui affiche en console la position de la Station spatiale internationale (ISS) et les personnes présentes à bord, d’après les données d’Open Notify.

## Prérequis

Python 3.14 recommandé, une connexion réseau et les dépendances de [requirements.txt](requirements.txt). Aucune clé API n’est utilisée.

## Installation et utilisation

Depuis la racine du dépôt, sous PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Sous macOS ou Linux, activer le venv avec `source .venv/bin/activate`.

## Fonctionnement

| Fonction | Rôle |
|---|---|
| `get_iss_position()` | Récupère les coordonnées et l’horodatage, puis convertit les coordonnées en nombres |
| `get_iss_occupants()` | Filtre la liste reçue pour ne conserver que les personnes associées à l’ISS |
| `show_iss_tracking_info()` | Affiche la position et la liste des occupants, avec l’heure locale |

Le script appelle deux URL HTTP configurées dans [main.py](main.py), avec un délai de 15 secondes par requête. En cas d’échec, il journalise l’erreur et indique quelle donnée est indisponible. Les deux appels sont indépendants : l’un peut aboutir si l’autre échoue.
