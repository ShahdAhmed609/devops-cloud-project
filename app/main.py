from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    notes = []  # stored in memory only

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    @app.get("/notes")
    def list_notes():
        return jsonify(notes), 200

    @app.post("/notes")
    def add_note():
        data = request.get_json(silent=True)
        if not data or not data.get("text"):
            return jsonify(error="text is required"), 400
        note = {"id": len(notes) + 1, "text": data["text"]}
        notes.append(note)
        return jsonify(note), 201

    return app


app = create_app()
