# AEOS API Gateway

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-REST%20API-green?logo=flask)
![License](https://img.shields.io/badge/License-MIT-yellow)

A Flask-based REST API that acts as a gateway to the **Nedap AEOS** access control system via its SOAP web services. It translates simple REST calls into AEOS SOAP requests, with optional Microsoft Graph (Outlook Calendar) and custom API integrations.

## Features

- **Person Search** — Query AEOS persons by last name via `GET /findPerson`
- **Outlook Calendar** — Create calendar events via Microsoft Graph
- **Custom API Forwarding** — Proxy requests to an external API
- **SQLite Caching** — Search results are stored locally for audit
- **Windows Service** — Run as a background Windows service
- **GUI Setup Wizard** — Configure via tkinter or CLI

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.9+ |
| Framework | Flask |
| SOAP Client | Zeep |
| Auth | MSAL (Microsoft Graph) |
| Database | SQLite |
| Service | pywin32 |

## Installation

```bash
# Clone the repository
git clone https://github.com/jmanu1983/aeos-api.git
cd aeos-api

# Create a virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Configuration

1. Copy the example configuration file:
   ```bash
   cp config.json.example config.json
   ```
2. Edit `config.json` with your AEOS server details, or run the setup wizard:
   ```bash
   python setup.py       # CLI wizard
   python setup_gui.py   # GUI wizard
   ```

## Usage

```bash
# Development server
python app.py

# Query AEOS
curl "http://localhost:8590/findPerson?last_name=Dupont"
```

### Run as Windows Service

```bash
python service.py install
python service.py start
```

## Project Structure

```
aeos-api/
├── app.py              # Main Flask application
├── service.py          # Windows service wrapper
├── setup.py            # CLI setup wizard
├── setup_gui.py        # GUI setup wizard (tkinter)
├── config.json.example # Configuration template
├── requirements.txt    # Python dependencies
└── README.md
```

## License

This project is licensed under the MIT License.
