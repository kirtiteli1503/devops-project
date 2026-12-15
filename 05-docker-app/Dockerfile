# Start from a small official Python image
FROM python:3.12-slim

# Work inside /app in the container
WORKDIR /app

# Copy our app into the image
COPY app.py .

# Do not run as root inside the container
RUN useradd --create-home appuser
USER appuser

# The app listens on this port
EXPOSE 8000

# Command that runs when the container starts
CMD ["python", "app.py"]
