from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # allows frontend to talk to backend

FILE = "notes.json"

def load_notes():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_notes(notes):
    with open(FILE, "w") as f:
        json.dump(notes, f, indent=2)

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(load_notes())

@app.route("/notes", methods=["POST"])
def add_note():
    notes = load_notes()
    data = request.get_json()
    notes.append({"text": data["text"]})
    save_notes(notes)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True, port=5000)