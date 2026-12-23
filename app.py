from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")

@app.route("/profile", methods=["POST"])
def profile():

    data = request.get_json()

    name = data.get("name", "").strip()
    bio = data.get("bio", "").strip()
    image = data.get("image", "").strip()

    if not name or not bio or not image:
        return jsonify({"error": "All fields are required"}), 400

    if len(bio) > 200:
        return jsonify({"error": "Bio must be below 200 characters"}), 400

    if not image.startswith("https://"):
        return jsonify({"error": "Image URL must start with https://"}), 400

    return jsonify({
        "name": name,
        "bio": bio,
        "image": image
    })

if __name__ == "__main__":
    app.run(debug=True)