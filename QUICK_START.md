# Quick Start Guide

## 🚀 Quick Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

3. **Run tests:**
   ```bash
   # All tests
   pytest
   
   # API tests only
   pytest -m api -v
   
   # UI tests only
   pytest -m ui -v
   ```

4. **View Allure report:**
   ```bash
   ./scripts/view_allure.sh
   ```

## 🌍 Environment Selection

### Run on Production
```bash
ENVIRONMENT=prod pytest
```

### Run on Localhost
```bash
ENVIRONMENT=local pytest
```

Or set in `.env` file:
```env
ENVIRONMENT=local
BASE_URL=http://127.0.0.1:8000
```

## 📊 Allure Reports

**Generate and view:**
```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

**Or use the script:**
```bash
./scripts/view_allure.sh
```

## 🎯 Common Commands

```bash
# Run specific test file
pytest tests/api/test_auth.py

# Run with verbose output
pytest -v

# Run with markers
pytest -m "api and not slow"

# Run and open Allure report
./scripts/run_tests.sh --env local --type all --open
```

