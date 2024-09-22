# AEOS API Gateway

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-green?logo=flask)
![License](https://img.shields.io/badge/License-MIT-yellow)

Passerelle REST API basée sur Flask pour le système de contrôle d'accès **Nedap AEOS**. Traduit des appels REST simples en requêtes SOAP vers AEOS, avec intégration optionnelle de Microsoft Graph (Outlook Calendar) et transfert vers des API externes.

## Fonctionnalités

- **Recherche de personnes** — Requête AEOS par nom via `GET /findPerson`
- **Calendrier Outlook** — Création d'événements via Microsoft Graph
- **Transfert API** — Proxy vers une API externe personnalisée
- **Cache SQLite** — Résultats de recherche stockés localement pour audit
- **Service Windows** — Exécution en tant que service d'arrière-plan
- **Assistant de configuration** — Interface graphique tkinter ou ligne de commande

## Stack technique

| Composant | Technologie |
|-----------|------------|
| Langage | Python 3.9+ |
| Framework | Flask |
| Client SOAP | Zeep |
| Authentification | MSAL (Microsoft Graph) |
| Base de données | SQLite |
| Service | pywin32 |

## Installation

```bash
# Cloner le dépôt
git clone https://github.com/jmanu1983/aeos-api.git
cd aeos-api

# Créer un environnement virtuel
python -m venv .venv
.venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt
```

## Configuration

1. Copier le fichier de configuration exemple :
   ```bash
   cp config.json.example config.json
   ```
2. Modifier `config.json` avec les paramètres de votre serveur AEOS, ou lancer l'assistant :
   ```bash
   python setup.py       # Assistant en ligne de commande
   python setup_gui.py   # Assistant graphique
   ```

## Utilisation

```bash
# Serveur de développement
python app.py

# Interroger AEOS
curl "http://localhost:8590/findPerson?last_name=Dupont"
```

### Exécuter en tant que service Windows

```bash
python service.py install
python service.py start
```

## Structure du projet

```
aeos-api/
├── app.py              # Application Flask principale
├── service.py          # Wrapper service Windows
├── setup.py            # Assistant de configuration CLI
├── setup_gui.py        # Assistant de configuration GUI (tkinter)
├── config.json.example # Modèle de configuration
├── requirements.txt    # Dépendances Python
└── README.md
```

## Licence

Ce projet est sous licence MIT.
