# Project 7: Simple CI/CD Pipeline (GitHub Actions)

Every push to main automatically tests the app, builds the Docker image,
checks that the container starts, and publishes the image to GitHub Container Registry.

    push -> run tests -> build image -> smoke test -> push image

The workflow file is at .github/workflows/ci.yml

## Problems I solved
- The push step failed with "error from registry: denied".
  Fixed by setting Workflow permissions to "Read and write" in repo Settings > Actions.

## What I learned
- CI = test every change automatically; CD = deliver it automatically
- A workflow has triggers (on), jobs, and steps; "needs" makes a job wait for another
- Reading failed logs step by step is the main debugging skill
