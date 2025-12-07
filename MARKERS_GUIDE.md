# Pytest Markers Usage Guide

All tests are now marked with appropriate markers. Here's how to use them:

## Available Markers

- `@pytest.mark.api` - API tests
- `@pytest.mark.ui` - UI tests  
- `@pytest.mark.smoke` - Smoke tests (critical path tests)
- `@pytest.mark.regression` - Regression tests
- `@pytest.mark.slow` - Slow running tests

## Basic Usage Examples

### Run all API tests
```bash
pytest -m api
```

### Run all UI tests
```bash
pytest -m ui
```

### Run all smoke tests
```bash
pytest -m smoke
```

### Run all regression tests
```bash
pytest -m regression
```

### Run all slow tests
```bash
pytest -m slow
```

## Combining Markers

### Run API smoke tests only
```bash
pytest -m "api and smoke"
```

### Run UI regression tests
```bash
pytest -m "ui and regression"
```

### Run all tests EXCEPT slow ones
```bash
pytest -m "not slow"
```

### Run API tests that are NOT slow
```bash
pytest -m "api and not slow"
```

### Run smoke tests from either API or UI
```bash
pytest -m "smoke"
```

## Combining Path and Markers

You can combine path selection with markers:

### Run UI tests in a specific directory
```bash
pytest tests/ui/ -m ui
```

### Run API tests in a specific file
```bash
pytest tests/api/test_auth.py -m api
```

**Note:** When you specify a path like `tests/ui/`, pytest will only look in that directory, so the `-m ui` marker is optional but can be used for additional filtering.

## Advanced Examples

### Run all tests except slow UI tests
```bash
pytest -m "not (ui and slow)"
```

### Run only smoke and regression tests
```bash
pytest -m "smoke or regression"
```

### Run API tests that are either smoke or regression
```bash
pytest -m "api and (smoke or regression)"
```

## List Available Markers

To see all registered markers:
```bash
pytest --markers
```

## List Tests by Marker

To see which tests match a marker (without running them):
```bash
# List all UI tests
pytest --collect-only -m ui

# List all smoke tests
pytest --collect-only -m smoke

# List all API tests
pytest --collect-only -m api
```

## Current Test Marking

### API Tests (all marked with `@pytest.mark.api`)
- `tests/api/test_auth.py` - Also marked `smoke` and `regression`
- `tests/api/test_transfers.py` - Marked `regression`
- `tests/api/test_wallets.py` - Marked `regression`
- `tests/api/test_currency_exchange.py` - Marked `regression` and `slow`
- `tests/api/test_money_request.py` - Marked `regression`

### UI Tests (all marked with `@pytest.mark.ui`)
- `tests/ui/test_login.py` - Also marked `smoke` and `regression`
- `tests/ui/test_registration.py` - Marked `regression`
- `tests/ui/test_transfers.py` - Marked `regression`
- `tests/ui/test_wallets.py` - Marked `regression`

## Common Workflows

### Quick smoke test run
```bash
pytest -m smoke -v
```

### Full regression suite
```bash
pytest -m regression -v
```

### API tests only (fast feedback)
```bash
pytest -m api -v
```

### UI tests only
```bash
pytest -m ui -v
```

### Skip slow tests during development
```bash
pytest -m "not slow" -v
```

## Tips

1. **Use `-v` for verbose output** to see which tests are running
2. **Use `--collect-only`** to preview which tests will run without executing them
3. **Combine with environment variables**:
   ```bash
   ENVIRONMENT=local pytest -m api
   ```
4. **Use markers in CI/CD** to run different test suites at different stages

## Troubleshooting

### "Unknown marker" error
If you get an error about unknown markers, make sure:
- `pytest.ini` has the markers defined
- You're using `--strict-markers` (which is set in pytest.ini)

### No tests collected
If no tests are collected:
- Check that tests are actually marked with the marker you're using
- Use `pytest --collect-only -m <marker>` to see what's available
- Verify the marker syntax is correct (use quotes for complex expressions)

