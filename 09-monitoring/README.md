# Project 9: Monitoring with Prometheus + Grafana

The app exposes numbers at /metrics. Prometheus collects them every 5 seconds.
Grafana draws them as live graphs. Prometheus also checks alert rules.

    app (/metrics) <- Prometheus (collects, stores, alert rules) <- Grafana (graphs)

## Run
    docker compose up -d --build
    bash generate_traffic.sh 120

## Open
- App metrics:  http://localhost:8000/metrics
- Prometheus:   http://localhost:9090   (try the query: sum(http_requests_total))
- Alert rules:  http://localhost:9090/alerts
- Grafana:      http://localhost:3000   (login admin / admin, dashboard "My App Overview")

## Trigger the alerts
    # High error rate: hammer the flaky page
    for i in $(seq 1 200); do curl -s -o /dev/null localhost:8000/error; done
    # App down:
    docker compose stop app      # wait ~1 minute, check /alerts
    docker compose start app

## Stop
    docker compose down

## Notes
- Ports are bound to 127.0.0.1 so only your own computer can reach them.
- admin/admin is for local learning only.
- Alerts show in Prometheus. Sending them to email/Slack needs Alertmanager (next step).

## What I learned
- Metrics: counters (only go up) and how rate() turns them into per-second values
- Prometheus pulls ("scrapes") metrics; the app does not push
- A dashboard shows the past; an alert rule tells you when to act
