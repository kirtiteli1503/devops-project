# Project 5: Dockerize a Basic App

Packages a tiny Python web app into a Docker image so it runs the same way on any machine.

## Files
- app.py: the web app (/ and /health)
- Dockerfile: the recipe for building the image
- .dockerignore: files to keep out of the image

## Run
docker build -t my-app .
docker run -d -p 8000:8000 --name my-app my-app

Open http://localhost:8000 and http://localhost:8000/health

## Useful commands
docker ps                 # running containers
docker logs my-app        # app output
docker stop my-app        # stop it
docker rm my-app          # remove it
docker images             # list images

## Use project 4 on it
bash ../04-health-check/health_check.sh http://localhost:8000/health

## What I learned
- Image = the recipe/package, container = a running copy of it
- -p 8000:8000 connects a port on my computer to the container
- Containers should not run as root
