#!/usr/bin/env bash
# Health check script: checks one or more URLs, logs the result,
# and (optionally) sends an alert to a Slack-style webhook when one is down.
#
# Usage:   bash health_check.sh <url> [more urls...]
# Example: bash health_check.sh https://example.com http://localhost:8080/health
#
# Optional settings (environment variables):
#   LOG_FILE     where to write results   (default: ~/health-check.log)
#   TIMEOUT      seconds to wait per URL  (default: 5)
#   WEBHOOK_URL  Slack/Discord-style webhook to alert (default: none)

set -u

LOG_FILE="${LOG_FILE:-$HOME/health-check.log}"
TIMEOUT="${TIMEOUT:-5}"
WEBHOOK_URL="${WEBHOOK_URL:-}"

if [[ $# -eq 0 ]]; then
  echo "Usage: $0 <url> [more urls...]"
  exit 1
fi

failures=0

for url in "$@"; do
  # curl prints the HTTP status code and the response time.
  # If the server can't be reached at all, curl reports code 000.
  result=$(curl -s -o /dev/null -m "$TIMEOUT" -w '%{http_code} %{time_total}' "$url" || true)
  code="${result%% *}"
  secs="${result##* }"
  now="$(date '+%Y-%m-%d %H:%M:%S')"

  # Codes 200-399 count as healthy. Anything else (404, 500, 000) is DOWN.
  if [[ "$code" =~ ^[0-9]+$ ]] && (( code >= 200 && code < 400 )); then
    status="UP"
  else
    status="DOWN"
    failures=$((failures + 1))
  fi

  line="$now $status code=$code time=${secs}s $url"
  echo "$line"
  echo "$line" >> "$LOG_FILE"

  # Send an alert if the service is down and a webhook is configured
  if [[ "$status" == "DOWN" && -n "$WEBHOOK_URL" ]]; then
    curl -s -m 10 -X POST -H 'Content-Type: application/json' \
      --data "{\"text\":\"ALERT: $url is DOWN (code $code) at $now\"}" \
      "$WEBHOOK_URL" > /dev/null || echo "(could not send alert)"
  fi
done

# Exit code 1 if anything failed, so other tools (cron, CI) can react
if (( failures > 0 )); then
  exit 1
fi
exit 0
