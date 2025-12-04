# Optional: Docker Setup

If you want to run the app in Docker containers:

## Build Docker Image

```bash
# Create Dockerfile in smart-app root
docker build -t smart-ml-app .
```

## Run Backend Container

```bash
docker run -p 5000:5000 smart-ml-app
```

## Access from Host

The frontend (frontend/index.html) can remain as-is, or:

```bash
docker run -p 8000:8000 -v $(pwd)/frontend:/app python:3.9 \
  sh -c "cd /app && python3 -m http.server 8000"
```

---

This file documents Docker setup for advanced users.
Recommended to learn the basic setup first before trying Docker.
