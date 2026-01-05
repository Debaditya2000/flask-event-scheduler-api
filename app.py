from flask import Flask, request, jsonify

app = Flask(__name__)

events = []
event_id_counter = 1


# ---------------- HOME ----------------
@app.route("/")
def home():
    return jsonify({"message": "Event Scheduler API Running"}), 200


# ---------------- CREATE EVENT ----------------
@app.route("/events", methods=["POST"])
def create_event():
    global event_id_counter

    data = request.get_json()

    if not data or "title" not in data or "date" not in data:
        return jsonify({"error": "Title and date are required"}), 400

    event = {
        "id": event_id_counter,
        "title": data["title"],
        "date": data["date"]
    }

    events.append(event)
    event_id_counter += 1

    return jsonify(event), 201


# ---------------- READ ALL EVENTS ----------------
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify(events), 200


# ---------------- READ SINGLE EVENT ----------------
@app.route("/events/<int:event_id>", methods=["GET"])
def get_event(event_id):
    for event in events:
        if event["id"] == event_id:
            return jsonify(event), 200
    return jsonify({"error": "Event not found"}), 404


# ---------------- UPDATE EVENT ----------------
@app.route("/events/<int:event_id>", methods=["PUT"])
def update_event(event_id):
    data = request.get_json()

    for event in events:
        if event["id"] == event_id:
            event["title"] = data.get("title", event["title"])
            event["date"] = data.get("date", event["date"])
            return jsonify(event), 200

    return jsonify({"error": "Event not found"}), 404


# ---------------- DELETE EVENT ----------------
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    for event in events:
        if event["id"] == event_id:
            events.remove(event)
            return jsonify({"message": "Event deleted successfully"}), 200

    return jsonify({"error": "Event not found"}), 404


@app.route('/favicon.ico')
def favicon():
    return '', 204


if __name__ == "__main__":
    app.run(debug=True)
