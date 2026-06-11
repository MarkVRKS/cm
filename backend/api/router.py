from fastapi import APIRouter

from api.v1.contracts import router as contracts_router

# Главный агрегирующий роутер API v1
api_router = APIRouter(prefix="/api/v1")

api_router.include_router(contracts_router)

# Здесь в будущем подключаем новые модули Семьи:
# from api.v1.auth import router as auth_router
# from api.v1.users import router as users_router
# api_router.include_router(auth_router)
# api_router.include_router(users_router)