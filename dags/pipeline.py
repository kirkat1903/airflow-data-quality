from datetime import timedelta
import pendulum
from airflow.sdk import dag, task, Param

def alert_failure(context):
    import logging
    import os
    import json
    from urllib.request import Request, urlopen
    message = "Data quality pipeline failed: " + context["task_instance"].task_id
    logging.error(message)
    url = os.getenv("ALERT_WEBHOOK_URL")
    if url:
        try:
            req = Request(url, data=json.dumps({"text": message}).encode(),
                          headers={"Content-Type": "application/json"})
            with urlopen(req, timeout=10):
                pass
        except Exception:
            logging.exception("Webhook delivery failed")

@dag(dag_id="data_quality", schedule="0 * * * *",
     start_date=pendulum.datetime(2025, 1, 1, tz="UTC"), catchup=False,
     default_args={"retries": 2, "retry_delay": timedelta(minutes=2),
                   "on_failure_callback": alert_failure},
     params={"dataset": Param("valid", enum=["valid", "invalid"])},
     tags=["quality", "monitoring"])
def quality():
    @task
    def extract():
        import csv
        from airflow.sdk import get_current_context
        dataset = get_current_context()["params"]["dataset"]
        paths = {"valid": "/opt/airflow/data/orders.csv",
                 "invalid": "/opt/airflow/data/orders_invalid.csv"}
        with open(paths[dataset]) as f:
            return list(csv.DictReader(f))

    @task
    def check(rows):
        from pipeline_logic import validate
        return validate(rows)

    @task
    def enforce(issues):
        import logging
        if issues:
            logging.error("Quality gate failed: %s", issues)
            raise ValueError("; ".join(issues))
        logging.info("All quality checks passed")

    enforce(check(extract()))

quality()
