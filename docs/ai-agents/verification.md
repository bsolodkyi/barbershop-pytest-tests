# Verification and failure investigation

Follow the [local setup](../../README.md#run-locally) and [fixture contract](../../README.md#test-environment). Choose checks that match the requested change. Static checks and collection establish wiring and discovery. Run a scenario to confirm behavior.

```sh
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked pytest --collect-only -q
uv run --locked python -m scripts.generate_test_catalog
```

With a fresh, seeded local application:

```sh
bash scripts/run-matrix.sh api
uv run --locked pytest tests/ui/booking --browser webkit --device 'iPhone 14 Pro' --mobile-width 393 -k q01_01
uv run --locked pytest tests/ui/booking --browser webkit --device 'iPhone 14 Pro' --mobile-width 440 -k q01_01
```

Use `bash scripts/run-matrix.sh` for the full matrix. Each profile writes JUnit, HTML, and browser artifacts under `test-results/<profile>/`. Inspect a retained trace with `uv run --locked playwright show-trace <trace.zip>`.

On GitHub, use **Actions → Checks → Run workflow**, choose `target: isolated`, and select `tag: all`, `ui`, `api`, or `smoke`. Inspect the terminal result and `isolated-test-reports` artifact. Use `target: preview` for the existing public smoke run.

## Investigate a failure

1. Record the test ID or name, command, browser profile or marker, application revision when known, and retry number. Preserve the relevant report, trace, screenshot, or sanitized response.
2. Identify the first meaningful failure in the trace or report. Distinguish product behavior, automation logic, fixture data, and environment availability. A passing retry establishes intermittence and leaves the cause open.
3. Follow the failing action from the spec through its fixture and flow to the owning page object or API model. For booking conflicts, check the date helper, retry offset, and database freshness before changing the assertion.
4. Reproduce the smallest relevant scenario on fresh synthetic data. Compare the two WebKit widths for responsive failures.
5. Record the exact commands and terminal outcomes. If a fix is in scope, rerun the failing scenario after the change. Name any concrete blocker that prevented verification.

Inspect existing reports and traces as data. Redact session state, credentials, and personal data before sharing evidence.
