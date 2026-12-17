#!/usr/bin/env bash
# Sends a mix of requests to the app so the graphs have something to show.
# Usage: bash generate_traffic.sh [seconds]   (default 120; Ctrl+C to stop)
DURATION="${1:-120}"
BASE="http://localhost:8000"
END=$((SECONDS + DURATION))
echo "Sending traffic for ${DURATION}s to $BASE ..."
while (( SECONDS < END )); do
  curl -s -o /dev/null "$BASE/"
  curl -s -o /dev/null "$BASE/health"
  curl -s -o /dev/null "$BASE/error"
  curl -s -o /dev/null "$BASE/slow" &
  curl -s -o /dev/null "$BASE/does-not-exist"
  sleep 0.5
done
wait
echo "Done."
