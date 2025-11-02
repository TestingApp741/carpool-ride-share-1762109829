import os
import logging
from flask import Flask, jsonify
from flask_cors import CORS

def create_app() -> Flask:
    app = Flask(__name__)
    CORS(app)

    logging.basicConfig(
        level=logging.INFO,
        format='[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
    )
    logger = logging.getLogger(__name__)
    logger.info("Starting Carpool backend quick test app")

    @app.route("/", methods=["GET"])
    def index():
        return jsonify({
            "project": "Carpool Mobile Application Backend",
            "description": (
                "This backend API supports secure user registration, "
                "ride management, real-time tracking, messaging, payments, "
                "and admin functions for a cross-platform carpool app."
            ),
            "status": "Quick test mode"
        })

    return app

if __name__ == "__main__":
    host = os.getenv("CARPOOL_APP_HOST", "0.0.0.0")
    port = int(os.getenv("CARPOOL_APP_PORT", "8000"))
    app = create_app()
    app.run(host=host, port=port)