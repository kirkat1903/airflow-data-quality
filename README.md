# Data Quality Monitoring

Educational Airflow 3.0 project: extract CSV → validate records → enforce quality gate. Runs hourly in UTC, with two retries and catchup disabled.

Checks missing IDs, duplicate IDs, invalid or negative prices, and empty datasets. Failed validation raises an exception and records an alert in task logs. An optional webhook sends failure notifications if configured.

## Run
```sh
docker compose up --build
```
Open http://localhost:8080, sign in with credentials from standalone logs, unpause the DAG and trigger it. Choose dataset "invalid" in DAG Params to demonstrate a failure. Inspect logs, select valid input in a new run, or fix the input and clear failed tasks.

## Tests
```sh
python -m pip install pytest
python -m pytest -q
```
Optional: set ALERT_WEBHOOK_URL in the environment before launching Compose. Never commit secrets. Runtime validation pending.
