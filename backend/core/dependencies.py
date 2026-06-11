from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from core.security import JWTService, JWTDecodeError
from schemas.auth import FamilyRole, UserContext
from schemas.common import ContractType
from permissions.matrix import can_access_contract, get_required_role

# Bearer-схема: auto_error=False позволяет обрабатывать гостей без исключения
_bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer_scheme),
) -> UserContext:
    """
    Базовая DI-зависимость аутентификации.
    
    - Если токен отсутствует → возвращает гостевой UserContext (не 401)
    - Если токен присутствует, но невалиден → 401
    - Если токен валиден → возвращает полный UserContext из payload
    
    Логика: гость может обратиться к публичным эндпоинтам без токена.
    Ограничение функциональности — задача `require_role` и `contract_access_guard`.
    """
    if credentials is None:
        return UserContext(
            user_id="anonymous",
            username="Anonymous Guest",
            role=FamilyRole.GUEST,
            is_family=False,
        )

    try:
        return JWTService.decode_to_user_context(credentials.credentials)
    except JWTDecodeError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
            headers={"WWW-Authenticate": "Bearer"},
        )


def require_family(
    user: UserContext = Depends(get_current_user),
) -> UserContext:
    """
    DI-зависимость: требует, что пользователь является членом Семьи.
    Отклоняет гостей с 403 Forbidden.
    """
    if not user.is_family:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Доступ закрыт: этот раздел Конторы — только для членов Семьи",
        )
    return user


def require_role(minimum_role: FamilyRole):
    """
    DI-фабрика зависимостей: требует минимального уровня роли.
    
    Использование:
        @router.post("/...", dependencies=[Depends(require_role(FamilyRole.CAPO))])
        
    или через Depends в параметрах хэндлера:
        async def handler(user = Depends(require_role(FamilyRole.SOLDIER))):
    """
    def _check(user: UserContext = Depends(get_current_user)) -> UserContext:
        if not user.has_min_role(minimum_role):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Недостаточно полномочий. "
                    f"Требуется ранг: {minimum_role.value.upper()}. "
                    f"Ваш ранг: {user.role.value.upper()}."
                ),
            )
        return user

    return _check


def contract_access_guard(contract_type: ContractType):
    """
    DI-фабрика: проверяет доступ пользователя к конкретному типу договора
    через ролевую матрицу permissions/matrix.py.
    
    Использование в роутере:
        @router.post("/generate/employment")
        async def gen_employment(
            data: EmploymentContractSchema,
            user: UserContext = Depends(contract_access_guard(ContractType.EMPLOYMENT))
        ):
    """
    def _guard(user: UserContext = Depends(get_current_user)) -> UserContext:
        if not can_access_contract(user.role, contract_type):
            required = get_required_role(contract_type)
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=(
                    f"Генерация документа «{contract_type.value}» недоступна для вашего ранга. "
                    f"Минимальный ранг: {required.value.upper()}. "
                    f"Ваш ранг: {user.role.value.upper()}. "
                    f"Для повышения — свяжитесь с Доном."
                ),
            )
        return user

    return _guard