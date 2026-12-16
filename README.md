# Projet DevSecOps

## Image Docker

```bash
docker build -t flask-demo --build-arg APP_VERSION=local .
docker run --rm -p 8080:8080 flask-demo
```

| Image | Taille |
|---|---|
| `flask-demo` (distroless) | 90.5 MB |
| `python:3.11-slim` | 189 MB |
