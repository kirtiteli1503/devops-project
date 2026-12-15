# Project 6: Nginx Reverse Proxy

Puts Nginx in front of the Dockerized app from project 5.
Visitors talk to Nginx, and Nginx forwards requests to the app.

    browser -> Nginx (port 8080) -> app container (port 8000, hidden)

## Run
    docker compose up -d --build
    curl localhost:8080
    curl localhost:8080/health

## See the custom error page
    docker compose stop app
    curl -i localhost:8080          # 502 with the "We'll be right back" page
    docker compose start app

## Read the logs (and use project 1!)
    cat logs/access.log
    python3 ../01-log-analyzer/analyze.py logs/access.log

## Monitor it (project 4)
    bash ../04-health-check/health_check.sh http://localhost:8080/health

## Stop everything
    docker compose down

## Why use a reverse proxy?
- Hides the app from the internet (only Nginx is exposed)
- One place for HTTPS, logging and error pages
- Can later spread traffic over several app copies (load balancing)

## What I learned
- Docker Compose runs several containers together
- Containers on the same Compose network reach each other by service name
- Nginx config: server, location, proxy_pass, error_page
