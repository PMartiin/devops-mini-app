from flask import Flask, jsonify, request

app = Flask(__name__)

items = [
    {"id": 1, "title": "Első felhő deploy teszt", "done": True}
]
next_id = 2


@app.get("/")
def index():
    return jsonify({
        "service": "DevOps Mini App",
        "status": "running",
        "endpoints": ["/health", "/items"]
    }), 200


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/items")
def list_items():
    return jsonify({"items": items, "count": len(items)}), 200


@app.post("/items")
def create_item():
    global next_id
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "A 'title' mező megadása kötelező."}), 400

    new_item = {"id": next_id, "title": title, "done": False}
    items.append(new_item)
    next_id += 1
    return jsonify(new_item), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)