from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config import settings
from core.security import JWTDecodeError
from api.router import api_router


# ─── Lifespan: инициализация и завершение ─────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan-менеджер приложения (FastAPI 0.95+, заменяет on_event deprecated).
    Всё до yield — startup, всё после — shutdown.
    """
    # Startup: прогрев фабрики (lazy imports загрузятся по первому запросу)
    from services.document_builders.factory import contract_factory
    print(
        f"🔥 ContentMafia KONTORA v{settings.VERSION} запущена. "
        f"Зарегистрировано типов договоров: {len(contract_factory.get_registered_types())}"
    )
    yield
    # Shutdown: освобождение ресурсов (при необходимости — закрыть DB-пул и т.д.)
    print("🌙 Контора закрывается. Omertà.")


# ─── Инициализация FastAPI ─────────────────────────────────────────────────────

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=(
        "Backend API платформы ContentMafia — La Famiglia Digitale. "
        "Флагманский продукт: КОНТОРА — генератор юридических документов."
    ),
    docs_url="/api/docs" if settings.ENV == "development" else None,
    redoc_url="/api/redoc" if settings.ENV == "development" else None,
    openapi_url="/api/openapi.json" if settings.ENV == "development" else None,
    lifespan=lifespan,
)

# ─── CORS ──────────────────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
    expose_headers=["Content-Disposition"],
)

# ─── Глобальные обработчики исключений ────────────────────────────────────────

@app.exception_handler(JWTDecodeError)
async def jwt_error_handler(request: Request, exc: JWTDecodeError) -> JSONResponse:
    """Перехватывает ошибки JWT-декодирования и возвращает структурированный 401"""
    return JSONResponse(
        status_code=status.HTTP_401_UNAUTHORIZED,
        content={
            "error": "authentication_failed",
            "detail": str(exc),
            "hint": "Получите новый пропуск у Консильери Семьи",
        },
        headers={"WWW-Authenticate": "Bearer"},
    )


@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    """Перехватывает ValueError из сервисного слоя (например, незарегистрированный тип)"""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "invalid_request",
            "detail": str(exc),
        },
    )


# ─── Системные эндпоинты ──────────────────────────────────────────────────────

@app.get("/api/healthcheck", tags=["System"], summary="Проверка жизнеспособности системы")
async def health_check() -> dict:
    """Публичный healthcheck — не требует авторизации"""
    return {
        "status": "operative",
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "environment": settings.ENV,
        "omerta": "La Famiglia Digitale è in piedi.",
    }


# ─── Подключение роутеров ─────────────────────────────────────────────────────

app.include_router(api_router)