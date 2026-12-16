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

## Contrôles des Pull Requests

Quatre PR volontairement défectueuses, fermées sans être fusionnées :

| PR | Erreur volontaire | Job en échec |
|---|---|---|
| #3 | un test faux | `tests` |
| #4 | une fonction sans test (couverture 72,5 %) | `tests` |
| #5 | `subprocess.run("ls", shell=True)` | `security` |
| #6 | un faux jeton `ghp_` | `secrets` |

### Test qui échoue (#3)
![Job tests en échec](docs/images/echec-test.png)

### Couverture sous 80 % (#4)
![Job tests en échec](docs/images/echec-couverture.png)

### Code à risque (#5)
![Job security en échec](docs/images/echec-securite.png)

### Faux secret (#6)
![Job secrets en échec](docs/images/echec-secret.png)

pip-audit a aussi trouvé une vraie faille dans Flask 3.0.3 (PYSEC-2026-2151) : la version est passée à 3.1.3.
