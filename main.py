from flask import Flask, jsonify
import os
from datetime import datetime

app = Flask(__name__)

@app.get("/")
def root():
    return jsonify({"service": "Notes API", "version": "1.0.0", "timestamp": datetime.utcnow().isoformat()})

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

NOTES = [
    {"id": 1, "title": "First Note", "body": "Hello from App Engine!"},
    {"id": 2, "title": "Second Note", "body": "App Engine is serverless."},
]

@app.get("/notes")
def list_notes():
    return jsonify(NOTES)

@app.get("/notes/<int:note_id>")
def get_note(note_id):
    note = next((n for n in NOTES if n["id"] == note_id), None)
    if not note:
        return jsonify({"error": "Not found"}), 404
    return jsonify(note)

@app.post("/notes")
def create_note():
    from flask import request
    data = request.get_json()
    new_note = {"id": len(NOTES) + 1, "title": data.get("title", ""), "body": data.get("body", "")}
    NOTES.append(new_note)
    return jsonify(new_note), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
