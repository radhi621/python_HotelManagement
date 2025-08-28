from flask import Flask, jsonify, request

app = Flask(__name__)

rooms = [
    {"id": 101, "type": "Single", "available": True},
    {"id": 102, "type": "Double", "available": True},
    {"id": 201, "type": "Suite", "available": False}
]

@app.route("/")
def home():
    return "🏨 Welcome to Hotel Management System Backend"

@app.route("/rooms", methods=["GET"])
def get_rooms():
    return jsonify(rooms)

@app.route("/book/<int:room_id>", methods=["POST"])
def book_room(room_id):
    for room in rooms:
        if room["id"] == room_id:
            if room["available"]:
                room["available"] = False
                return jsonify({"message": f"Room {room_id} booked successfully!"})
            else:
                return jsonify({"error": "Room already booked!"}), 400
    return jsonify({"error": "Room not found!"}), 404

@app.route("/free/<int:room_id>", methods=["POST"])
def free_room(room_id):
    for room in rooms:
        if room["id"] == room_id:
            if not room["available"]:
                room["available"] = True
                return jsonify({"message": f"Room {room_id} is now available!"})
            else:
                return jsonify({"error": "Room already free!"}), 400
    return jsonify({"error": "Room not found!"}), 404

@app.route("/delete/<int:room_id>", methods=["DELETE"])
def delete_room(room_id):
    for room in rooms:
        if room["id"] == room_id:
            rooms.remove(room)
            return jsonify({"message": f"Room {room_id} deleted successfully!"})
    return jsonify({"error": "Room not found!"}), 404

@app.route("/add", methods=["POST"])
def add_room():
    new_room = request.get_json()
    rooms.append(new_room)
    return jsonify({"message": "Room added successfully!", "room": new_room}), 201

if __name__ == "__main__":
    app.run(debug=True)
