# Fintech Auto Tests

Automated test suite for I-BANK fintech application with support for both API and UI testing.

## 🚀 Features

- **API Testing**: Comprehensive REST API test coverage
- **UI Testing**: End-to-end browser automation with Playwright
- **Multi-Environment Support**: Run tests against production or localhost
- **Database Isolation**: Automatic test database selection for local environment
- **Allure Reporting**: Beautiful test reports with detailed execution history
- **Page Object Model**: Maintainable UI test structure
- **Service Layer Pattern**: Clean API test organization

## 📋 Prerequisites

- Python 3.11+
- pip (Python package manager)
- Node.js (for Playwright browsers)
- MongoDB (for local testing)
- Allure CLI (for viewing reports)

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd fintech-auto-tests
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
playwright install
```

### 4. Install Allure CLI

**macOS (using Homebrew):**
```bash
brew install allure
```

**Linux:**
```bash
# Download from https://github.com/allure-framework/allure2/releases
# Or use SDKMAN:
sdk install allure
```

**Windows:**
```bash
# Download from https://github.com/allure-framework/allure2/releases
# Or use Scoop:
scoop install allure
```

### 5. Configure environment

Copy the example environment file and configure it:

```bash
cp .env.example .env
```

Edit `.env` file with your settings:

```env
# Environment Configuration
# Set to 'prod' for production or 'local' for localhost
ENVIRONMENT=local

# Base URL for the application
# Production: https://qa-portfolio-aleksei-47741cb36d62.herokuapp.com
# Local: http://127.0.0.1:8000
BASE_URL=http://127.0.0.1:8000
```

## 🎯 Environment Configuration

### Production Environment

When running tests against production:

```env
ENVIRONMENT=prod
BASE_URL=https://qa-portfolio-aleksei-47741cb36d62.herokuapp.com
```

### Local Environment

When running tests against localhost:

```env
ENVIRONMENT=local
BASE_URL=http://127.0.0.1:8000
```

## 🧪 Running Tests

### Quick Start

Run all tests:
```bash
pytest
```

Run only API tests:
```bash
pytest tests/api/ -m api
```

Run only UI tests:
```bash
pytest tests/ui/ -m ui
```

### Using Environment Variables

Set environment for a single run:

**Production:**
```bash
ENVIRONMENT=prod pytest tests/api/
```

**Local:**
```bash
ENVIRONMENT=local pytest tests/ui/
```

### Using the Test Runner Script

A convenient script is provided for running tests:

```bash
# Run all tests in local environment
./scripts/run_tests.sh --env local --type all

# Run API tests in production
./scripts/run_tests.sh --env prod --type api

# Run UI tests in local environment and open Allure report
./scripts/run_tests.sh --env local --type ui --open
```

**Script Options:**
- `--env, --environment ENV`: Set environment (prod|local)
- `--type TYPE`: Run specific test type (api|ui|all)
- `--open`: Open Allure report after execution
- `--help, -h`: Show help message

### Test Markers

Tests are organized with markers for selective execution:

```bash
# Run smoke tests
pytest -m smoke

# Run regression tests
pytest -m regression

# Run slow tests
pytest -m slow

# Run API tests
pytest -m api

# Run UI tests
pytest -m ui

# Combine markers
pytest -m "api and not slow"
```

## 📊 Allure Reports

### Generate Report

After running tests, generate the Allure report:

```bash
allure generate allure-results --clean -o allure-report
```

### View Report

Open the report in your browser:

```bash
allure open allure-report
```

The report will automatically open in your default browser at `http://localhost:XXXX`.

### Continuous Reporting

For continuous viewing during development:

```bash
# Terminal 1: Run tests
pytest

# Terminal 2: Serve report (auto-updates)
allure serve allure-results
```

### Report Features

- **Test Execution History**: Track test runs over time
- **Detailed Steps**: See API requests/responses and UI actions
- **Screenshots**: Automatic screenshots on UI test failures
- **Environment Info**: View test environment configuration
- **Trends**: Track test stability and performance

## 📁 Project Structure

```
fintech-auto-tests/
├── config/                 # Configuration files
│   ├── __init__.py        # Config exports
│   ├── constants.py       # Application constants
│   └── settings.py        # Environment settings
├── pages/                 # Page Object Models (UI)
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   └── ...
├── services/              # API service clients
│   ├── base_api.py
│   ├── auth_api.py
│   ├── wallet_api.py
│   └── ...
├── tests/                 # Test files
│   ├── api/               # API tests
│   └── ui/                # UI tests
├── utils/                 # Utility functions
│   ├── data_generators.py # Test data generation
│   └── validators.py      # Response validators
├── scripts/               # Helper scripts
│   └── run_tests.sh       # Test runner script
├── conftest.py            # Pytest fixtures
├── pytest.ini             # Pytest configuration
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `ENVIRONMENT` | Test environment (prod\|local) | `local` | No |
| `BASE_URL` | Application base URL | `http://127.0.0.1:8000` | No |


## 🧩 Test Data

Test data is generated dynamically using Faker:
- User credentials
- Wallet balances
- Transfer amounts
- Transaction categories

All test data is isolated per test execution to prevent conflicts.

## 🐛 Troubleshooting

### Playwright Browser Issues

If Playwright browsers are not installed:

```bash
playwright install
```

### Allure Report Not Opening

Make sure Allure CLI is installed and in your PATH:

```bash
allure --version
```

### Connection Errors

**Local Environment:**
- Ensure the application is running on `http://127.0.0.1:8000`
- Verify MongoDB is running and accessible

**Production Environment:**
- Verify network connectivity
- Check if the production URL is accessible
- Review firewall/proxy settings

### Import Errors

Make sure you're in the project root and virtual environment is activated:

```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

## 🧹 Code Quality

### Linting

```bash
ruff check .
```

### Formatting

```bash
ruff format .
```

### Pre-commit Hooks

Install pre-commit hooks:

```bash
pre-commit install
```

## 🔗 Links

- **Production Application**: https://qa-portfolio-aleksei-47741cb36d62.herokuapp.com/
- **Allure Framework**: https://docs.qameta.io/allure/
- **Playwright**: https://playwright.dev/python/
- **Pytest**: https://docs.pytest.org/
