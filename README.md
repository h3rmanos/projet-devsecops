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

## Déploiement avec Argo CD

| Environnement | Dossier | Namespace | Mise à jour |
|---|---|---|---|
| Staging | `deploy/staging` | `flask-staging` | automatique, après chaque fusion |
| Production | `deploy/prod` | `flask-prod` | par une PR de promotion relue |

### Mise à jour automatique de staging
La version change après le commit du workflow, sans commande de déploiement.

![Staging avant](docs/images/staging-avant.png)
![Staging après](docs/images/staging-apres.png)

### Promotion en production
Nouveau message déployé sur staging, la production garde l'ancienne version :

![Staging, nouvelle version](docs/images/staging-daniel.png)
![Production, ancienne version](docs/images/prod-avant-promotion.png)

Après la fusion de la PR de promotion (#12), la production a la même image que staging :

![Production après la promotion](docs/images/prod-apres-promotion.png)

### Auto-réparation
J'ai passé staging à 3 réplicas à la main. Argo CD est revenu à 1, la valeur écrite dans Git, en 1 seconde :

```
kubectl -n flask-staging scale deployment flask-demo --replicas=3

Scaled up replica set flask-demo-5776cc4fdc from 1 to 3
Scaled down replica set flask-demo-5776cc4fdc from 3 to 1
```

### Signature des images
Non réalisée : le professeur a indiqué que cette partie n'était pas obligatoire.
