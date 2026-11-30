
import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import (
    Counter,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

from app.api.routes import answers, domains, health, questions, sessions
from app.core.config import settings
from app.database import session as db_session


logger = logging.getLogger("uvicorn")


@asynccontextmanager
async def lifespan(app: FastAPI):
    # ÉTAPE 2.6 : tentative de connexion PostgreSQL au démarrage
    try:
        db_session.init_db()
        db_session.set_db_available(True)
        logger.info("PostgreSQL connecté, tables créées.")
    except Exception as e:
        db_session.set_db_available(False)
        logger.warning(
            f"PostgreSQL indisponible ({e}). "
            "Mode démo en mémoire activé."
        )

    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan,
)


# ============================================================
# PROMETHEUS METRICS
# ============================================================

HTTP_REQUESTS_TOTAL = Counter(
    "http_requests_total",
    "Nombre total de requêtes HTTP",
    ["method", "path", "status"],
)

HTTP_REQUEST_DURATION = Histogram(
    "http_request_duration_seconds",
    "Durée des requêtes HTTP en secondes",
    ["method", "path"],
)


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    # Utiliser le chemin de la route pour éviter
    # un nombre excessif de labels différents.
    route = request.scope.get("route")
    path = getattr(route, "path", "unmatched")

    # Ne pas comptabiliser l'endpoint /metrics lui-même.
    if path != "/metrics":
        HTTP_REQUESTS_TOTAL.labels(
            method=request.method,
            path=path,
            status=str(response.status_code),
        ).inc()

        HTTP_REQUEST_DURATION.labels(
            method=request.method,
            path=path,
        ).observe(duration)

    return response


@app.get("/metrics", include_in_schema=False)
def prometheus_metrics():
    return Response(
        content=generate_latest(),
        headers={
            "Content-Type": CONTENT_TYPE_LATEST,
        },
    )


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# API ROUTES
# ============================================================

app.include_router(
    health.router,
    prefix=settings.API_PREFIX,
)

app.include_router(
    domains.router,
    prefix=settings.API_PREFIX,
)

app.include_router(
    questions.router,
    prefix=settings.API_PREFIX,
)

app.include_router(
    answers.router,
    prefix=settings.API_PREFIX,
)

app.include_router(
    sessions.router,
    prefix=settings.API_PREFIX,
)


# ============================================================
# ROOT HEALTH CHECK
# ============================================================

@app.get("/health", tags=["health"])
def root_health():
    return {
        "status": "ok",
        "docs": "/docs",
    }
