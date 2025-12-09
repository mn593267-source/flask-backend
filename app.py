from flask import Flask, request, jsonify
from flask_cors import CORS

from services.ahmia import search_ahmia_service
from services.deep_search import deep_search_service

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return {"message": "Dark Search Backend Running!"}

@app.route("/api/search", methods=["POST"])
def search():
    data = request.get_json()
    query = data.get("query")
    if not query:
        return jsonify({"error": "Query is required"}), 400
    
    result = search_ahmia_service(query)
    return jsonify(result)

@app.route("/api/deep-search", methods=["POST"])
def deep_search():
    data = request.get_json()
    onion_links = data.get("onion_links", [])
    limit = data.get("limit", 10)

    result = deep_search_service(onion_links, limit)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
