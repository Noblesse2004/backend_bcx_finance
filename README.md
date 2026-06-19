# BCX Finance – Backend API

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED)
![License](https://img.shields.io/badge/license-MIT-lightgrey)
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

## 🎯 Contexte

Ce projet a été réalisé dans le cadre du concours **Fintech Apprentice Africa**.

Le besoin identifié est celui d'une commerçante burkinabè qui gère ses activités sur papier et ne dispose pas de données financières structurées.

L'objectif est de transformer des opérations quotidiennes en historique financier exploitable par les institutions bancaires afin de faciliter l'accès au crédit.

Le backend est conçu selon une approche **Offline First**, adaptée aux contraintes de faible bande passante et de connectivité intermittente.

## 🌳 Branching Strategy

Le projet suit une organisation inspirée de Git Flow.

```

main
│
├── develop
│
├── feature/xxx


```

### Description

| Branche | Description |
|----------------|--------------------------------|
| main | Version stable |
| develop | Branche d'intégration |
| feature/* | Développement d'une fonctionnalité ou resolution d'une erreur |

Les corrections de concurrence et les améliorations de robustesse sont développées dans des branches dédiées avant intégration.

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
Repository Layer (accès données)
  ↓
SQLAlchemy 2.x (async)
  ↓
PostgreSQL 16
```

**Principes respectés** : Clean Architecture · Repository Pattern · Service Layer · SOLID · Offline First · Idempotence via `client_transaction_id`

---
## 📶 Offline First

Le backend est conçu pour fonctionner avec une application mobile Offline First.

Principes :

- stockage local côté mobile (SQLite)
- synchronisation différée par batch
- identifiant client_transaction_id
- synchronisation idempotente
- prévention des doublons
- calcul du solde côté serveur

Cette approche permet de limiter la consommation de bande passante et de garantir le fonctionnement même en cas de connexion intermittente.

## 🔐 Sécurité

L'API applique plusieurs bonnes pratiques :

- Authentification JWT (Access + Refresh)
- Hash Argon2
- Validation Pydantic v2
- Soft Delete
- UUID sur toutes les entités
- Transactions ACID PostgreSQL
- Gestion des IntegrityError
- Synchronisation idempotente
- Pool de connexions configuré
- Savepoints PostgreSQL (Nested Transactions)

## ⚡ Résilience & Concurrence

Le backend a été optimisé pour gérer les accès concurrents.

### Implémentations

- Configuration du pool SQLAlchemy
- Gestion des IntegrityError (HTTP 409)
- Savepoints PostgreSQL (Nested Transactions)
- Synchronisation batch idempotente
- Rollback automatique
- Prévention des PendingRollbackError

Ces optimisations garantissent une meilleure stabilité sous forte concurrence tout en restant compatibles avec une architecture Offline First.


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

## 💡 Philosophie du projet

BCX Finance ne cherche pas uniquement à enregistrer des transactions.

Son objectif est de produire un historique financier fiable permettant à une PME africaine de démontrer sa capacité financière et de faciliter son accès au crédit.

Toutes les décisions techniques ont été prises en privilégiant :

- simplicité ;
- robustesse ;
- maintenabilité ;
- évolutivité ;
- sécurité ;
- adaptation aux contraintes de faible bande passante.