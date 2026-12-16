# Journal d'usage de l'IA

| Date et étape | Outil IA et objectif du prompt | Ce que j'ai retenu | Ce que j'ai vérifié, modifié ou rejeté |
|---|---|---|---|
| 16/12/2026, fiche 2 | Claude : créer le dossier du projet et y recopier les fichiers fournis par le prof et le .gitignore des consignes | Le .venv sépare les paquets du projet du reste du PC. | J'ai lancé pytest (2 passed) et ruff moi-même. |
| 16/12/2026, fiche 2 | Claude : écrire l'endpoint /about dans app.py | @app.get donne l'adresse, la fonction en dessous renvoie la réponse en JSON. | J'ai lancé l'appli avec flask run et ouvert / dans le navigateur. |
| 16/12/2026, fiche 2 | Claude : écrire les tests test_about et test_page_inconnue dans test_app.py | assert vérifie un résultat. Une page qui n'existe pas renvoie 404. | J'ai ouvert /test dans le navigateur : Not Found. pytest lancé par Claude : 4 passed. |
| 16/12/2026, fiche 2 | Claude : écrire le Dockerfile et le .dockerignore (usage de l'IA autorisé à l'oral par le prof pour la tâche 2), construire et tester l'image | La première étape installe les paquets, l'image finale ne garde que le nécessaire. | J'ai lancé le conteneur et ouvert localhost:8080 : la version affichée est local. |
| 16/12/2026, fiche 3 | Claude : écrire pr-checks.yml et ci-main.yml (usage de l'IA autorisé à l'oral par le prof) et corriger la version de Flask | Une PR lance 4 contrôles en parallèle. La fusion construit l'image, l'envoie dans ECR et met à jour le tag. | J'ai créé le dépôt ECR et les secrets, puis fusionné : CI main est passée. Les 4 PR défectueuses (créées par Claude) échouent dans le bon job. |
| 16/12/2026, fiche 4 | Claude : écrire les manifestes de staging et prod et les deux Applications Argo CD | Argo CD surveille un dossier Git et met le cluster dans le même état. Kustomize remplace l'image par celle d'ECR. | J'ai créé le cluster, installé Argo CD et appliqué les deux Applications : le pod de staging est Running. |
| 16/12/2026, fiche 4 | Claude : écrire le workflow promote-prod.yml | à compléter | à compléter |
