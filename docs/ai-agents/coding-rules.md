# Coding rules

## Scenario and layer ownership

- Keep the spec focused on business intent, relevant setup, and observable outcomes. Preserve case IDs shared with the companion suite.
- Put locators in page objects or components. Prefer scoped roles, labels, and existing test IDs. Use exact Ukrainian labels where their accessible names matter.
- Put reusable orchestration and assertions in flows, HTTP calls and response decoding in API models, and synthetic scenario values in test data. Construct the objects in fixtures.
- Wait for the relevant user-visible state or network response. Fixed sleeps make the scenario slower without proving that the state is ready.

## Stack conventions

- Keep API fixtures registered via the [root conftest](../../conftest.py). The [booking model fixture](../../fixtures/booking/api/booking_model.py) owns the lifetime of its HTTPX client.
- Expose browser fixtures through the [booking conftest](../../tests/ui/booking/conftest.py) or [smoke conftest](../../tests/ui/smoke/conftest.py). The [UI conftest](../../tests/ui/conftest.py) owns shared browser context settings.
- Request fixtures by name in typed test function parameters. Express steps through named flow calls. Use synchronous `playwright.sync_api` for the browser and keep API tests independent of `page`.
- Initialize fixed locators in page constructors. Follow snake_case naming, Ruff, and strict mypy as configured in [pyproject.toml](../../pyproject.toml).

## Reliability and tags

- Use the [booking date helper](../../helpers/booking/time.py) and preserve the existing profile or viewport and retry offsets. Reusing a reserved slot across attempts can create a conflict the application is meant to reject.
- Reuse seeded roles and synthetic contacts. Keep role checks, response status, and the observable difference in slot availability specific to the contract.
- Use the registered pytest markers `api`, `ui`, and `smoke`. The [matrix runner](../../scripts/run-matrix.sh) maps tag selections to `pytest -m` and browser profiles. When adding a selectable tag, update its runner selection and [Checks workflow](../../.github/workflows/checks.yml) together.
- Update the README coverage table when the business intent or supported profile changes.
