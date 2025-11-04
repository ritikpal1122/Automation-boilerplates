.PHONY: help selenium playwright cypress api-requests rest-assured appium locust
help:
	@echo "Targets: selenium, playwright, cypress, api-requests, rest-assured, appium, locust"

selenium:
	cd web_ui/selenium && python -m pip install -r requirements.txt && pytest -q

playwright:
	cd web_ui/playwright && npm install && npx playwright install --with-deps && npm test

cypress:
	cd web_ui/cypress && npm install && npx cypress run

api-requests:
	cd api/pytest_requests && python -m pip install -r requirements.txt && pytest -q

rest-assured:
	cd api/rest_assured && mvn -B test

appium:
	cd mobile/appium && python -m pip install -r requirements.txt && pytest -q

locust:
	cd performance/locust && python -m pip install -r requirements.txt && echo "Run: locust -f locustfile.py --host=$${BASE_URL:-https://example.org} --headless -u 10 -r 2 -t 1m"
