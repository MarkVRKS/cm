from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class FamilyRole(str, Enum):
    """
    Иерархия ролей Семьи ContentMafia.
    Уровень привилегий растёт сверху вниз.
    """
    GUEST = "guest"                 # Анонимный гость — минимальный доступ
    ASSOCIATE = "associate"         # Ассоциат — базовый доступ к простым документам
    SOLDIER = "soldier"             # Солдат — расширенный пакет договоров
    CAPO = "capo"                   # Капо — полный пакет, приоритетная генерация
    CONSIGLIERE = "consigliere"     # Консильери — полный доступ + аналитика
    DON = "don"                     # Дон — суперадминистратор платформы


# Уровни привилегий для быстрого сравнения
ROLE_HIERARCHY: dict[FamilyRole, int] = {
    FamilyRole.GUEST: 0,
    FamilyRole.ASSOCIATE: 1,
    FamilyRole.SOLDIER: 2,
    FamilyRole.CAPO: 3,
    FamilyRole.CONSIGLIERE: 4,
    FamilyRole.DON: 5,
}


class TokenPayload(BaseModel):
    """
    Структура payload JWT-токена.
    sub — subject (ID пользователя в БД).
    """
    sub: str = Field(..., description="UUID пользователя — субъект токена")
    role: FamilyRole = Field(default=FamilyRole.GUEST, description="Роль пользователя в Семье")
    username: str = Field(..., description="Отображаемое имя пользователя")
    exp: Optional[int] = Field(None, description="Unix timestamp истечения токена")
    iat: Optional[int] = Field(None, description="Unix timestamp выдачи токена")
    jti: Optional[str] = Field(None, description="JWT ID — уникальный идентификатор токена")


class UserContext(BaseModel):
    """
    Контекст аутентифицированного пользователя, передаваемый между слоями приложения.
    Создаётся из декодированного TokenPayload и используется в DI-зависимостях.
    """
    user_id: str
    username: str
    role: FamilyRole
    is_family: bool = Field(
        description="True если пользователь — член Семьи (не гость)"
    )

    @classmethod
    def from_token_payload(cls, payload: TokenPayload) -> "UserContext":
        return cls(
            user_id=payload.sub,
            username=payload.username,
            role=payload.role,
            is_family=payload.role != FamilyRole.GUEST,
        )

    def has_min_role(self, required_role: FamilyRole) -> bool:
        """Проверяет, что у пользователя достаточный уровень доступа"""
        return ROLE_HIERARCHY.get(self.role, 0) >= ROLE_HIERARCHY.get(required_role, 0)


class TokenResponse(BaseModel):
    """Ответ на успешную аутентификацию"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int = Field(description="Время жизни токена в секундах")
    role: FamilyRole
    username: str