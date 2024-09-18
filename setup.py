"""
Interactive CLI setup wizard for the AEOS API Gateway.

Generates a config.json file based on user selections.
"""

import json
import os

WS_CALLS = [
    {"name": "findPerson", "description": "Find a person by last name"},
    {"name": "getPerson", "description": "Get person details by ID"},
    {"name": "updatePerson", "description": "Update person details"},
    {"name": "deletePerson", "description": "Delete a person by ID"},
]

API_INTEGRATIONS = [
    {"name": "Outlook Calendar", "description": "Microsoft Graph calendar integration"},
    {"name": "Custom API", "description": "Forward requests to a custom API"},
]


def prompt_selections(items, label):
    """Display a numbered list and return selected item names."""
    print(f"\nSelect the {label} to include (comma-separated numbers):")
    for i, item in enumerate(items, 1):
        print(f"  {i}. {item['name']} - {item['description']}")
    raw = input("Your selections: ").strip()
    if not raw:
        return []
    indices = [int(x.strip()) - 1 for x in raw.split(",")]
    return [items[i]["name"] for i in indices if 0 <= i < len(items)]


def run_setup():
    """Run the interactive setup wizard and write config.json."""
    print("=== AEOS API Gateway - Setup ===\n")

    selected_ws = prompt_selections(WS_CALLS, "Web Service calls")
    selected_api = prompt_selections(API_INTEGRATIONS, "API integrations")

    server_ip = input("\nAEOS server IP or hostname: ").strip()
    server_port = input("AEOS server port [8590]: ").strip() or "8590"
    update_interval = input("Update interval in minutes [1]: ").strip() or "1"

    config = {
        "ws_calls": selected_ws,
        "api_integrations": selected_api,
        "server_ip": server_ip,
        "server_port": server_port,
        "update_interval": update_interval,
        "api_servers": {},
    }

    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

    print(f"\nConfiguration saved to {config_path}")


if __name__ == "__main__":
    run_setup()
