import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import auth, businesses, categories, clients, reports, transactions, users
from app.core.config import settings
from app.core.exceptions import AppException
from app.middlewares.logging import logging_middleware
from app.utils.seeder import seed_syscohada_categories

logging.basicConfig(level=logging.INFO)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Logique exécutée au démarrage
    await seed_syscohada_categories()
    yield
    # Logique exécutée à l'arrêt (rien pour le moment)

app = FastAPI(
    title=settings.APP_NAME,
    description="API Fintech MVP – PME Africaines",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(logging_middleware)


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": exc.detail, "data": None},
    )


for router in [auth.router, users.router, businesses.router, categories.router, clients.router, transactions.router, reports.router]:
    app.include_router(router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok", "app": settings.APP_NAME}
