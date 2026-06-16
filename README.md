# BCX Finance – Backend API

> MVP Fintech pour PME africaines · FastAPI · PostgreSQL 16 · Docker

---

## Présentation

**BCX Finance** permet à une commerçante de digitaliser ses transactions quotidiennes et de générer des données financières fiables exploitables par des institutions bancaires.

| Fonctionnalité | Statut |
|----------------|--------|
| Authentification JWT (Access + Refresh, Argon2) | ✅ |
| Gestion des entreprises (PME) | ✅ |
| Catégories comptables SYSCOHADA | ✅ |
| Gestion des clients | ✅ |
| Transactions financières (CRUD + soft delete) | ✅ |
| Calcul dynamique du solde | ✅ |
| Synchronisation batch idempotente (Offline First) | ✅ |
| Rapports financiers (résumé + mensuel) | ✅ |
| Swagger / OpenAPI | ✅ |
| Docker + PostgreSQL 16 | ✅ |
| Tests pytest | ✅ |

---

## 🚀 Lancement en moins de 5 minutes

### Prérequis

- [Docker](https://docs.docker.com/get-docker/) ≥ 24
- [Docker Compose](https://docs.docker.com/compose/) v2

### Étapes

```bash
# 1. Cloner le dépôt
git clone https://github.com/Noblesse2004/backend_bcx_finance.git
cd backend_bcx_finance

# 2. Configurer les variables d'environnement
cp .env.example .env
# Editez .env et renseignez SECRET_KEY et DB_PASSWORD

# 3. Démarrer les services (DB + API + migrations automatiques)
docker compose up --build -d

# 4. Vérifier que l'API répond
curl http://localhost:8000/health
# → {"status": "ok", "app": "BCX Finance"}

# 5. Accéder à la documentation Swagger
open http://localhost:8000/docs
```

> **Note** : Les migrations Alembic s'exécutent automatiquement au démarrage du conteneur `api`.

---

## 📁 Structure du projet

```
backend_bcx_finance/
├── app/
│   ├── api/v1/          # Routers FastAPI (auth, businesses, categories, clients, transactions, reports)
│   ├── core/            # Config, sécurité JWT, dépendances, exceptions
│   ├── database/        # Session SQLAlchemy async
│   ├── middlewares/     # Logging middleware
│   ├── models/          # Modèles SQLAlchemy (6 tables)
│   ├── repositories/    # Couche d'accès aux données (Repository Pattern)
│   ├── schemas/         # Schémas Pydantic v2
│   ├── services/        # Logique métier (Service Layer)
│   ├── utils/           # Utilitaires
│   └── main.py          # Point d'entrée FastAPI
├── alembic/             # Migrations Alembic
│   └── versions/
│       └── 0001_initial_schema.py
├── tests/               # Tests pytest-asyncio
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── alembic.ini
├── requirements.txt
└── postman_collection.json
```

---

## 🌐 Routes API principales

Préfixe : `/api/v1`

### Auth
| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/auth/register` | Inscription |
| POST | `/auth/login` | Connexion |
| POST | `/auth/refresh` | Renouveler les tokens |
| GET | `/users/me` | Profil utilisateur |

### Businesses (Entreprises)
| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/businesses` | Créer une entreprise |
| GET | `/businesses` | Lister mes entreprises |
| GET | `/businesses/{id}` | Détail d'une entreprise |
| PUT | `/businesses/{id}` | Modifier |
| DELETE | `/businesses/{id}` | Soft Delete |

### Transactions
| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/businesses/{id}/transactions` | Créer une transaction |
| GET | `/businesses/{id}/transactions` | Lister (filtres + pagination) |
| GET | `/businesses/{id}/transactions/balance` | Calculer le solde |
| GET | `/businesses/{id}/transactions/{tid}` | Détail |
| PUT | `/businesses/{id}/transactions/{tid}` | Modifier |
| DELETE | `/businesses/{id}/transactions/{tid}` | Soft Delete |
| POST | `/businesses/{id}/sync/transactions` | Sync batch Offline First |

### Reports (Rapports)
| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/businesses/{id}/reports/summary` | Résumé financier global |
| GET | `/businesses/{id}/reports/monthly` | Rapport mensuel détaillé |

---

## 🔒 Format de réponse standard

```json
{
  "success": true,
  "message": "...",
  "data": {}
}
```

---

## 🧪 Tests

```bash
# Depuis la racine du projet (hors Docker)
pip install -r requirements.txt
pytest -v
```

Les tests utilisent SQLite en mémoire — aucune base PostgreSQL requise pour les tests.

---

## 🛠️ Commandes utiles

```bash
# Voir les logs de l'API
docker compose logs -f api

# Lancer les migrations manuellement
docker compose exec api alembic upgrade head

# Créer une nouvelle migration
docker compose exec api alembic revision --autogenerate -m "description"

# Stopper les services
docker compose down

# Stopper et supprimer les volumes
docker compose down -v
```

---

## ⚙️ Variables d'environnement

| Variable | Description | Exemple |
|----------|-------------|---------|
| `DATABASE_URL` | URL SQLAlchemy async | `postgresql+asyncpg://user:pass@db:5432/bcx_finance` |
| `SECRET_KEY` | Clé secrète JWT (hex 32 bytes) | `openssl rand -hex 32` |
| `ALGORITHM` | Algorithme JWT | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Durée du token d'accès | `30` |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Durée du refresh token | `7` |
| `DEBUG` | Mode debug SQLAlchemy | `false` |

---

## 🏗️ Architecture

```
FastAPI
  ↓
API Routers (aucune logique métier)
  ↓
Service Layer (logique métier, transactions ACID)
  ↓
Repository Layer (accès données, SELECT FOR UPDATE)
  ↓
SQLAlchemy 2.x (async)
  ↓
PostgreSQL 16
```

**Principes respectés** : Clean Architecture · Repository Pattern · Service Layer · SOLID · Offline First · Idempotence via `client_transaction_id`

---

## 📦 Stack technique

| Composant | Version |
|-----------|---------|
| Python | 3.12 |
| FastAPI | ≥ 0.111 |
| SQLAlchemy | ≥ 2.0 |
| Alembic | ≥ 1.13 |
| Pydantic | v2 |
| PostgreSQL | 16 |
| asyncpg | ≥ 0.29 |
| pwdlib (Argon2) | ≥ 0.2 |
| python-jose | ≥ 3.3 |
| pytest-asyncio | ≥ 0.23 |
