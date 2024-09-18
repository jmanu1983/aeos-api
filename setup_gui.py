"""
GUI setup wizard for the AEOS API Gateway configuration.

Provides a tkinter interface to select SOAP operations, API integrations,
and server connection settings. Generates config.json on save.
"""

import json
import os
import tkinter as tk
from tkinter import messagebox, simpledialog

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


def save_config(config: dict):
    """Write configuration to config.json."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)
    messagebox.showinfo("Configuration", "Configuration saved successfully!")


def run_setup_gui():
    """Launch the tkinter configuration window."""
    root = tk.Tk()
    root.title("AEOS API Gateway - Configuration")

    row = 0
    tk.Label(root, text="Web Service calls:", font="bold").grid(
        row=row, column=0, columnspan=2, sticky="w", padx=8, pady=(8, 2)
    )
    row += 1

    ws_vars = []
    for call in WS_CALLS:
        var = tk.BooleanVar()
        ws_vars.append(var)
        tk.Checkbutton(
            root, text=f"{call['name']} - {call['description']}", variable=var
        ).grid(row=row, column=0, sticky="w", padx=16)
        row += 1

    tk.Label(root, text="API integrations:", font="bold").grid(
        row=row, column=0, columnspan=2, sticky="w", padx=8, pady=(8, 2)
    )
    row += 1

    api_vars = []
    for api in API_INTEGRATIONS:
        var = tk.BooleanVar()
        api_vars.append(var)
        tk.Checkbutton(
            root, text=f"{api['name']} - {api['description']}", variable=var
        ).grid(row=row, column=0, sticky="w", padx=16)
        row += 1

    tk.Label(root, text="AEOS server IP / hostname:").grid(row=row, column=0, sticky="e", padx=8)
    server_ip_entry = tk.Entry(root, width=30)
    server_ip_entry.grid(row=row, column=1, padx=8)
    row += 1

    tk.Label(root, text="AEOS server port:").grid(row=row, column=0, sticky="e", padx=8)
    server_port_entry = tk.Entry(root, width=30)
    server_port_entry.insert(0, "8590")
    server_port_entry.grid(row=row, column=1, padx=8)
    row += 1

    tk.Label(root, text="Update interval (min):").grid(row=row, column=0, sticky="e", padx=8)
    interval_entry = tk.Entry(root, width=30)
    interval_entry.insert(0, "1")
    interval_entry.grid(row=row, column=1, padx=8)
    row += 1

    def on_submit():
        selected_ws = [WS_CALLS[i]["name"] for i, v in enumerate(ws_vars) if v.get()]
        selected_api = [API_INTEGRATIONS[i]["name"] for i, v in enumerate(api_vars) if v.get()]
        server_ip = server_ip_entry.get().strip()
        server_port = server_port_entry.get().strip()

        if not selected_ws or not server_ip or not server_port:
            messagebox.showerror("Error", "Please select at least one WS call and fill in server details.")
            return

        config = {
            "ws_calls": selected_ws,
            "api_integrations": selected_api,
            "server_ip": server_ip,
            "server_port": server_port,
            "update_interval": interval_entry.get().strip() or "1",
            "api_servers": {},
        }

        if "Outlook Calendar" in selected_api:
            config["tenant_id"] = simpledialog.askstring("Microsoft Graph", "Azure Tenant ID:") or ""
            config["client_id"] = simpledialog.askstring("Microsoft Graph", "Azure Client ID:") or ""
            config["client_secret"] = simpledialog.askstring("Microsoft Graph", "Azure Client Secret:") or ""

        if "Custom API" in selected_api:
            url = simpledialog.askstring("Custom API", "Custom API base URL:") or ""
            config["api_servers"]["Custom API"] = url

        save_config(config)
        root.destroy()

    tk.Button(root, text="Save Configuration", command=on_submit).grid(
        row=row, column=0, columnspan=2, pady=12
    )

    root.mainloop()


if __name__ == "__main__":
    run_setup_gui()
