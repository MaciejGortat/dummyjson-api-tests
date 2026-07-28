# DummyJSON API Tests

Automated test suite for [DummyJSON](https://dummyjson.com/) REST API built with Python, pytest, and requests.

## Tech Stack

* **Python 3.12+**
* **pytest** – test runner
* **requests** – HTTP client
* **pydantic** – response schema validation

## Scope of Tests

* **Authentication:** Login flows, missing/invalid credentials (`400 Bad Request`).
* **Products API:** Search, boundary values (empty strings, special characters), non-existent resources (`404 Not Found`).
* **Schema Validation:** Strict Pydantic model validation for product endpoints.
* **Error Handling & Mocking:** Simulated network timeouts and `500 Internal Server Error` responses.

## Project Structure

```text
├── schemas/               # Pydantic models
│   └── product_schema.py
├── tests/                 # Test suites
│   ├── test_auth.py
│   └── test_products.py
├── conftest.py            # Shared fixtures and request/response logging hooks
├── pyproject.toml         # Dependencies and pytest configuration
└── README.md
```

## Setup

### The project is meant to be run on Linux or WSL (Windows Subsystem for Linux)

1. Clone the repository and run the setup script:

```bash
git clone git@github.com:MaciejGortat/dummyjson-api-tests.git
cd dummyjson-api-tests
chmod +x setup.sh
./setup.sh
```

2. Activate the virtual environment:

```bash
source .venv/bin/activate
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run a specific test file
```bash
pytest tests/test_products.py
```

### Run a specific single test function
```bash
pytest tests/test_products.py::test_product_json_schema
```