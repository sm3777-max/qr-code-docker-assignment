# Dockerized QR Code Generator

This is a simple Python application that generates a QR code from a given URL.

This project has been dockerized as part of a school assignment, demonstrating how to build, run, and push a Docker image to DockerHub.

## How to Run

1.  Build the Docker image: `docker build -t qr-code-generator .`
2.  Run the container: `docker run --rm -v "$(pwd)/qr_codes":/app/qr_codes qr-code-generator --url https://www.your-url.com`