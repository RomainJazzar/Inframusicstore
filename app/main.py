
from flask import jsonify, send_file
from database import create_app, db
from routes import bp as api_blueprint
import os

app = create_app()
app.register_blueprint(api_blueprint)

@app.route("/")
def index():
    return jsonify({"message": "InfraMusicStore API is running"}), 200

@app.route("/docs")
def docs():
    swagger_path = os.path.join(os.path.dirname(__file__), "..", "swagger.yaml")
    return send_file(swagger_path, mimetype="text/yaml")

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000)
