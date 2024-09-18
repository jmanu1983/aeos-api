"""
AEOS REST API Gateway

A Flask-based REST API that acts as a gateway to the Nedap AEOS access control
system via its SOAP web services. Supports person search, Microsoft Graph
calendar integration, and custom API forwarding.
"""

import json
import logging
import os
import sqlite3

import msal
import requests
from flask import Flask, jsonify, request
from requests.packages.urllib3.exceptions import InsecureRequestWarning
from zeep import Client, Settings
from zeep.transports import Transport

# Disable SSL verification warnings (AEOS often uses self-signed certificates)
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)


def load_config():
    """Load application configuration from config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, encoding="utf-8") as f:
        return json.load(f)


config = load_config()

# AEOS SOAP client setup
AEOS_WSDL = f"https://{config['server_ip']}:{config['server_port']}/aeosws?wsdl"
session = requests.Session()
session.verify = False
transport = Transport(session=session)
settings = Settings(strict=False, xml_huge_tree=True)
client = Client(AEOS_WSDL, transport=transport, settings=settings)
logger.info("AEOS SOAP client initialized: %s", AEOS_WSDL)

# SQLite cache database
DATABASE = os.path.join(os.path.dirname(__file__), "data.db")


def init_db():
    """Initialize the SQLite database for caching search results."""
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS person_search
               (id INTEGER PRIMARY KEY, last_name TEXT, result TEXT)"""
        )
        conn.commit()


init_db()


def save_to_db(last_name, result):
    """Persist a search result to the local SQLite cache."""
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            "INSERT INTO person_search (last_name, result) VALUES (?, ?)",
            (last_name, result),
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "AEOS API Gateway is running"})


if "findPerson" in config.get("ws_calls", []):

    @app.route("/findPerson", methods=["GET"])
    def find_person():
        """Search for a person in AEOS by last name."""
        last_name = request.args.get("last_name")
        if not last_name:
            return jsonify({"error": "last_name parameter is required"}), 400

        search_criteria = {"PersonInfo": {"LastName": last_name}}

        try:
            response = client.service.findPerson(search_criteria)
            save_to_db(last_name, json.dumps(response))
            return jsonify(response)
        except Exception as exc:
            logger.error("findPerson failed for '%s': %s", last_name, exc)
            save_to_db(last_name, json.dumps({"error": str(exc)}))
            return jsonify({"error": str(exc)}), 500


# ---------------------------------------------------------------------------
# Microsoft Graph integration (Outlook Calendar)
# ---------------------------------------------------------------------------

def _get_graph_token():
    """Acquire an OAuth2 token for Microsoft Graph API."""
    authority = f"https://login.microsoftonline.com/{config['tenant_id']}"
    scope = ["https://graph.microsoft.com/.default"]

    cca = msal.ConfidentialClientApplication(
        config["client_id"],
        authority=authority,
        client_credential=config["client_secret"],
    )
    result = cca.acquire_token_silent(scope, account=None)
    if not result:
        result = cca.acquire_token_for_client(scopes=scope)
    return result["access_token"]


if "Outlook Calendar" in config.get("api_integrations", []):

    @app.route("/outlook", methods=["POST"])
    def outlook():
        """Create an Outlook calendar event via Microsoft Graph."""
        data = request.get_json()
        event = {
            "subject": data.get("subject"),
            "body": {"contentType": "HTML", "content": data.get("content")},
            "start": {"dateTime": data.get("start"), "timeZone": "Europe/Zurich"},
            "end": {"dateTime": data.get("end"), "timeZone": "Europe/Zurich"},
        }
        token = _get_graph_token()
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
        resp = requests.post(
            "https://graph.microsoft.com/v1.0/me/events",
            headers=headers,
            json=event,
        )
        return jsonify(resp.json()), resp.status_code


# ---------------------------------------------------------------------------
# Custom API forwarding
# ---------------------------------------------------------------------------

if "Custom API" in config.get("api_integrations", []):

    @app.route("/custom_api", methods=["POST"])
    def custom_api():
        """Forward a request to a custom external API."""
        data = request.get_json()
        resp = requests.post(config["api_servers"]["Custom API"], json=data)
        return jsonify(resp.json()), resp.status_code


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true",
        host=config["server_ip"],
        port=int(config["server_port"]),
    )
