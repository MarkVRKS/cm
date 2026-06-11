import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from jose.exceptions import ExpiredSignatureError

from config import settings
from schemas.auth import FamilyRole, TokenPayload, UserContext


class JWTService:
    """
    Сервис работы с JWT-токенами.
    Инкапсулирует encode/decode и верификацию подписи.
    Является stateless — не хранит состояния, только операции над токенами.
    """

    _algorithm: str = settings.JWT_ALGORITHM
    _secret: str = settings.JWT_SECRET_KEY
    _access_expire_minutes: int = settings.ACCESS_TOKEN_EXPIRE_MINUTES

    @classmethod
    def create_access_token(
        cls,
        user_id: str,
        username: str,
        role: FamilyRole,
        expires_delta: Optional[timedelta] = None,
    ) -> str:
        """
        Генерирует подписанный JWT access-токен.

        Args:
            user_id:      UUID пользователя из БД (становится полем sub)
            username:     Отображаемое имя пользователя
            role:         Роль в иерархии Семьи
            expires_delta: Кастомное время жизни (по умолчанию из конфига)

        Returns:
            Строка JWT-токена
        """
        now = datetime.now(tz=timezone.utc)
        expire = now + (expires_delta or timedelta(minutes=cls._access_expire_minutes))

        payload = {
            "sub": user_id,
            "username": username,
            "role": role.value,
            "exp": expire,
            "iat": now,
            "jti": str(uuid.uuid4()),
            "iss": "ContentMafia-Kontora",
        }
        return jwt.encode(payload, cls._secret, algorithm=cls._algorithm)

    @classmethod
    def decode_token(cls, token: str) -> TokenPayload:
        """
        Декодирует и верифицирует JWT-токен.

        Args:
            token: Строка JWT-токена из заголовка Authorization

        Returns:
            TokenPayload — десериализованный payload

        Raises:
            JWTDecodeError: При невалидной подписи или истечении срока
        """
        try:
            raw_payload = jwt.decode(
                token,
                cls._secret,
                algorithms=[cls._algorithm],
                options={"verify_exp": True},
            )
        except ExpiredSignatureError:
            raise JWTDecodeError("Пропуск в Контору просрочен — токен истёк")
        except JWTError as exc:
            raise JWTDecodeError(f"Недействительный токен: {exc}") from exc

        try:
            return TokenPayload(
                sub=raw_payload["sub"],
                role=FamilyRole(raw_payload.get("role", FamilyRole.GUEST.value)),
                username=raw_payload.get("username", "Anonymous"),
                exp=raw_payload.get("exp"),
                iat=raw_payload.get("iat"),
                jti=raw_payload.get("jti"),
            )
        except (KeyError, ValueError) as exc:
            raise JWTDecodeError(f"Повреждённая структура токена: {exc}") from exc

    @classmethod
    def decode_to_user_context(cls, token: str) -> UserContext:
        """
        Удобный метод: декодирует токен и сразу возвращает UserContext.
        Используется в DI-зависимостях FastAPI.
        """
        payload = cls.decode_token(token)
        return UserContext.from_token_payload(payload)

    @classmethod
    def token_expires_in_seconds(cls) -> int:
        """Возвращает время жизни access-токена в секундах для ответа клиенту"""
        return cls._access_expire_minutes * 60


class JWTDecodeError(Exception):
    """Собственное исключение для ошибок декодирования JWT"""
    pass


# Синглтон-инстанс для DI
jwt_service = JWTService()