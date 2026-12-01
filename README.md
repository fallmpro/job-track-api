# Job Track API

API REST pour suivre ses candidatures d'alternance ou d'emploi : entreprises, offres, statut de chaque candidature, relances et statistiques.

> 🚧 Projet en cours de développement.

## Stack

- Python 3.12+
- Django 5.2 (LTS)
- Django REST Framework
- SQLite en développement (PostgreSQL prévu)

## Fonctionnalités

- [x] Squelette du projet et endpoint de santé (`/api/health/`)
- [ ] Modèles : entreprises, candidatures, relances
- [ ] Endpoints CRUD
- [ ] Authentification JWT (chaque utilisateur ne voit que ses candidatures)
- [ ] Filtres, recherche et pagination
- [ ] Statistiques (taux de réponse, candidatures par statut…)
- [ ] Documentation Swagger / OpenAPI
- [ ] Tests automatisés (pytest)
- [ ] Docker + PostgreSQL
- [ ] Intégration continue (GitHub Actions)
- [ ] Déploiement en ligne

## Installation

```bash
git clone https://github.com/fallmpro/job-track-api.git
cd job-track-api

# Créer et activer un environnement virtuel
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env   # sous Windows : copy .env.example .env
# puis remplir DJANGO_SECRET_KEY dans .env

# Créer la base de données et lancer le serveur
python manage.py migrate
python manage.py runserver
```

L'API répond alors sur http://127.0.0.1:8000/api/health/

## Lancer les tests

```bash
python manage.py test
```

## Auteur

**Mouhamad Fall** — étudiant en Bachelor Développeur Full Stack à ENSITECH
GitHub : [@fallmpro](https://github.com/fallmpro)

## Licence

MIT
