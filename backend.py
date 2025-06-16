from flask import Flask, request, jsonify
import subprocess
import json
import re
import shlex
import os

app = Flask(__name__)

# Load database
with open("apikey_test_database.json") as f:
    SERVICE_DB = json.load(f)

# Sanitization helper
def clean_output(output):
    ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    cleaned = ansi_escape.sub('', output)
    return re.sub(r'[^\x20-\x7E\n\r\t]', '', cleaned)

# Command execution logic
def generate_command(raw_cmd, token):
    token = shlex.quote(token.strip())
    placeholders = [
        r"TOKEN_HERE", r"ACCESS_TOKEN", r"<TOKEN>", r"\{token\}", r"\{access_token\}", r"=TOKEN", r"=KEY_HERE"
    ]
    for ph in placeholders:
        raw_cmd = re.sub(ph, token, raw_cmd, flags=re.IGNORECASE)
    return raw_cmd

@app.route("/services", methods=["GET"])
def list_services():
    return jsonify({item["service"]: item["raw_command"] for item in SERVICE_DB})

@app.route("/check", methods=["POST"])
def check_key():
    data = request.get_json()
    token = data.get("token", "").strip()
    service = data.get("service", "").strip()

    if not token or not service:
        return jsonify({"error": "Service and token are required"}), 400

    results = []
    for entry in SERVICE_DB:
        if entry["service"].lower() == service.lower():
            command = generate_command(entry["raw_command"], token)
            try:
                proc = subprocess.run(
                    command,
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=20
                )
                results.append({
                    "command": command,
                    "output": clean_output(proc.stdout),
                    "error": clean_output(proc.stderr) if proc.returncode != 0 else None
                })
            except Exception as e:
                results.append({
                    "command": command,
                    "error": f"Execution failed: {str(e)}"
                })

    if not results:
        return jsonify({"error": f"No test found for service: {service}"}), 404

    return jsonify({"service": service, "results": results})

if __name__ == "__main__":
    app.run(debug=True)
