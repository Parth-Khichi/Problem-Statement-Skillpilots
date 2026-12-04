
# Flask Endpoint + Selenium Smoke Test

## 1. Project Overview

This project implements a minimal Flask microservice
with a health-check API and automated Selenium smoke test.

The Selenium script launches a headless Chrome browser,
accesses the Flask health endpoint and validates the JSON
response.

## 2. Technology Stack

- Python 3.11+
- Flask 3.x
- Selenium 4.x
- Google Chrome
- Git
- Docker

## 3. Project Structure

```text
flask-selenium-smoke-test/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── README.md
├── .gitignore
│
└── tests/
    ├── __init__.py
    └── smoke_test.py
```

## 4. Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Start Flask Application

```bash
python app.py
```

Default server address:

http://127.0.0.1:5000

## 6. Health Endpoint

Method: GET

URL:

http://127.0.0.1:5000/health

Expected response:

```json
{
    "status": "ok",
    "timestamp": 1796370000
}
```

The timestamp represents current Unix epoch seconds.

## 7. Available Endpoints

| Method | Endpoint | Description |
| GET | /health | Health check |
| GET | /status | Service status |
| GET | /metrics | Monitoring metrics |
| GET | /version | Application version |
| GET | /ping | Liveness check |
| GET | /config | Safe configuration |
| GET | /debug | Safe diagnostics |

## 8. Run Selenium Smoke Test

Keep the Flask application running.

Open another terminal and execute:

```bash
python tests/smoke_test.py
```

The test runs Chrome in headless mode.

## 9. Test Validation

The smoke test verifies:

- JSON response is valid.
- Status key exists.
- Timestamp key exists.
- Status equals "ok".
- Timestamp is an integer.

Exit codes:

- 0 = Test passed
- Non-zero = Test failed

## 10. Environment Configuration

Windows PowerShell:

```powershell
$env:FLASK_HOST="127.0.0.1"
$env:FLASK_PORT="5000"
python app.py
```

For the Selenium test:

```powershell
$env:HEALTH_URL="http://127.0.0.1:5000/health"
python tests/smoke_test.py
```

## 11. Docker Instructions

Build the Docker image:

```bash
docker build -t flask-health-service .
```

Run the container:

```bash
docker run -p 5000:5000 flask-health-service
```

Access:

http://127.0.0.1:5000/health

## 12. Git Commands

Initialize repository:

```bash
git init
```

Add project files:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Initial Flask health service and Selenium smoke test"
```

## 13. Future Enhancements

- Additional monitoring endpoints
- Database-backed health logs
- CI/CD integration
- Prometheus monitoring
- Docker-based automated testing

## 14. Author

Flask Endpoint + Selenium Smoke Test
