# SauceDemo — Playwright Python Test Automation Framework

A production-style end-to-end UI test automation framework built with **Playwright + Pytest**,
using the **Page Object Model (POM)**, targeting [saucedemo.com](https://www.saucedemo.com).

## 🏗️ Architecture

```
saucedemo-framework/
├── config/environments/     # qa.json, staging.json — switch envs via --env flag
├── pages/                   # Page Object classes (locators + actions only)
├── tests/                   # Test files — assertions + business flow only
├── data/                    # JSON test data for data-driven tests
├── utils/                   # logger.py, data_reader.py
├── reports/                 # HTML report, screenshots, logs (auto-generated)
├── conftest.py               # Fixtures: browser/context/page, env switching, auto-screenshot
├── pytest.ini                # Markers + default CLI options
└── .github/workflows/ci.yml  # CI pipeline
```

## ⚙️ Setup

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install
```

## 🚀 Running Tests

```bash
# Run everything
pytest

# Run against a specific environment
pytest --env qa
pytest --env staging

# Run by marker
pytest -m smoke
pytest -m sanity
pytest -m regression
pytest -m "smoke or sanity"

# Run a specific file or function
pytest tests/test_login.py
pytest tests/test_login.py::test_valid_login

# Run headed / slowed down (edit headless:false in config/environments/qa.json, or use staging.json which is headed by default)
pytest --env staging

# Parallel execution
pytest -n 4

# Re-run only failed tests from last run
pytest --lf

# Retry flaky tests
pytest --reruns 2
```

## 📊 Reports

After any run, open:
```
reports/html/report.html
```
Logs are written per-run to `reports/logs/`. Screenshots on failure are auto-saved to `reports/screenshots/`.

## 🧪 What's covered

| File | Coverage |
|---|---|
| `test_login.py` | Valid login (parametrized users), invalid login (parametrized errors), logout |
| `test_inventory.py` | Product listing, add to cart (single/multiple), sort by price & name |
| `test_cart.py` | Add/remove items, cart badge count, continue shopping |
| `test_checkout.py` | Full E2E checkout, form validation, order total |

## 🔑 Design principles

- **POM**: every page's locators and actions live in `pages/`, never inline in tests
- **Fixtures over setup/teardown**: `conftest.py` handles all browser lifecycle
- **Data-driven**: credentials and checkout info come from `data/users.json`, not hardcoded
- **Environment-agnostic**: `--env qa` / `--env staging` swaps base URL, headless mode, timeouts
- **CI-ready**: GitHub Actions runs `smoke` on every push, `regression` on a nightly schedule
- **Debuggable failures**: auto-screenshot + structured logs on any failed test, no need to reproduce locally first

## 🧩 Extending the framework

- **New page** → add a class in `pages/`, inherit `BasePage`
- **New test data** → add fields to `data/users.json`, no code changes needed for existing parametrized tests
- **New environment** → add `config/environments/<name>.json`
- **New marker** → register in `pytest.ini`, then use `@pytest.mark.<name>`
