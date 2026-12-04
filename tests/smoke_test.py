
import json
import logging
import os
import sys

from selenium import webdriver
from selenium.webdriver.common.by import By


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

HEALTH_URL = os.getenv(
    "HEALTH_URL",
    "http://127.0.0.1:5000/health"
)


def run_smoke_test():
    """Execute the Flask health endpoint smoke test."""

    driver = None

    try:
        logger.info("Starting Selenium smoke test")

        # Configure headless Chrome
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(options=options)

        # Open the Flask endpoint
        logger.info("Opening health endpoint: %s", HEALTH_URL)
        driver.get(HEALTH_URL)

        # Read JSON response from browser
        response_text = driver.find_element(
            By.TAG_NAME, "body"
        ).text

        data = json.loads(response_text)

        # Validate required keys
        assert "status" in data, "Missing status key"
        assert "timestamp" in data, "Missing timestamp key"

        # Validate status value
        assert data["status"] == "ok", "Status is not ok"

        # Validate timestamp type
        assert isinstance(data["timestamp"], int), (
            "Timestamp must be an integer"
        )

        logger.info("PASS: Required JSON keys exist")
        logger.info("PASS: Status equals 'ok'")
        logger.info("PASS: Timestamp is an integer")
        logger.info("ALL TESTS PASSED")

    except Exception:
        logger.exception("SMOKE TEST FAILED")
        raise

    finally:
        if driver:
            driver.quit()
            logger.info("Browser closed")


if __name__ == "__main__":
    try:
        run_smoke_test()
        sys.exit(0)
    except Exception:
        sys.exit(1)
