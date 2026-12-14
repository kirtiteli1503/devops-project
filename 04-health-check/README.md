# Project 4: Health Check Script

Checks whether websites or services are up, logs every result, and can send an alert when one is down.

## Run it
```bash
bash health_check.sh https://example.com
bash health_check.sh https://example.com https://this-site-does-not-exist-12345.com
cat ~/health-check.log
```
Output looks like:
```
2026-12-14 06:30:01 UP   code=200 time=0.21s https://example.com
2026-12-14 06:30:02 DOWN code=000 time=0.00s https://this-site-does-not-exist-12345.com
```
`code=000` means the server could not be reached at all.

## Run it automatically every 5 minutes (cron)
```
*/5 * * * * /bin/bash /full/path/to/health_check.sh https://example.com
```

## Optional: alerts
Set a webhook (Slack, Discord-compatible) and failures will send a message:
```bash
WEBHOOK_URL="https://hooks.slack.com/services/XXX" bash health_check.sh https://example.com
```
Never commit a real webhook URL to GitHub. Keep it in an environment variable.

## Next steps
- Alert by email using AWS SNS
- Check ports (database, SSH) with `nc -z host port`
- Run it against the sample app in the Docker project
