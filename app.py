
import time
import logging

from flask import Flask, jsonify
from config import Config


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)

    @app.route("/health", methods=["GET"])
    def health():
        """Return the current application health."""

        logger.info("Health endpoint accessed")

        return jsonify({
            "status": "ok",
            "timestamp": int(time.time())
        }), 200

    return app


app = create_app()


if __name__ == "__main__":
    logger.info("Starting Flask application")

    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )
