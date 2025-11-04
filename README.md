# Automation Boilerplate

A multi-stack automation testing boilerplate covering Web UI (Selenium, Playwright, Cypress), API (PyTest+Requests, REST Assured), Mobile (Appium Python), and Performance (JMeter, Locust). Includes example CI for GitHub Actions and Jenkins.

## Structure

```
automation-boilerplate/
├── web_ui/
│   ├── selenium/
│   ├── playwright/
│   └── cypress/
├── api/
│   ├── pytest_requests/
│   └── rest_assured/
├── mobile/
│   └── appium/
├── performance/
│   ├── jmeter/
│   └── locust/
└── ci_cd/
    ├── github_actions/
    └── jenkins/
```

## Quickstart

- Environment variables:
  - Web UI base URL: `BASE_URL=https://example.org`
  - API base URL: `API_BASE_URL=https://httpbin.org`

### Web UI

- Selenium (Python):
  1. `cd web_ui/selenium`
  2. `python -m pip install -r requirements.txt`
  3. `pytest`

- Playwright (TypeScript):
  1. `cd web_ui/playwright`
  2. `npm install`
  3. `npx playwright install --with-deps`
  4. `npm test`

- Cypress:
  1. `cd web_ui/cypress`
  2. `npm install`
  3. `npx cypress run`

### API

- PyTest + Requests:
  1. `cd api/pytest_requests`
  2. `python -m pip install -r requirements.txt`
  3. `pytest`

- REST Assured (Maven):
  1. `cd api/rest_assured`
  2. `mvn -B test`

### Mobile (Appium, Python)

- Requires device/emulator and app under test; set `APPIUM_SERVER_URL`, `PLATFORM_NAME`, `APP_PATH`, `AUTOMATION_NAME`.
  1. `cd mobile/appium`
  2. `python -m pip install -r requirements.txt`
  3. `pytest`

### Performance

- JMeter: place `.jmx` files under `performance/jmeter/test_plans/`.
- Locust:
  1. `cd performance/locust`
  2. `python -m pip install -r requirements.txt`
  3. `locust -f locustfile.py --host=https://example.org` (use `--headless` for CI)

## CI/CD

- GitHub Actions workflows in `ci_cd/github_actions/` cover each stack.
- Jenkinsfile in `ci_cd/jenkins/` provides a multi-stage pipeline; adjust agents and labels.

## Notes

- Defaults target public demo endpoints: `https://example.org` and `https://httpbin.org`.
- Replace with your system under test and expand tests as needed.

## Getting Started for New Users

1. Copy `.env.example` to `.env` and adjust values.
2. Run stack of choice using `make <target>` (see `Makefile`).
3. Explore the example tests and extend them.

## Conventions

- Each stack has its own README and minimal example tests.
- Use env vars (`BASE_URL`, `API_BASE_URL`) to target your system.
- Artifacts (screenshots, traces) are captured on failures where supported.
