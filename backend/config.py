import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    # ─── Мета-информация проекта ───────────────────────────────────────────────
    PROJECT_NAME: str = Field(default="ContentMafia — Kontora API")
    VERSION: str = Field(default="2.0.0")
    ENV: str = Field(default="development")
    API_V1_PREFIX: str = Field(default="/api/v1")

    # ─── CORS ──────────────────────────────────────────────────────────────────
    CORS_ORIGINS: list[str] = Field(
        default=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "https://localhost:3000",
        ]
    )

    # ─── JWT / Безопасность ─────────────────────────────────────────────────────
    # В .env на продакшене заменить на вывод: openssl rand -hex 32
    JWT_SECRET_KEY: str = Field(default="REPLACE_ME_IN_PRODUCTION_openssl_rand_hex_32")
    JWT_ALGORITHM: str = Field(default="HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=1440)   # 24 часа
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=30)

    # ─── Юридические константы РФ ───────────────────────────────────────────────
    PENALTY_RATE_GK_RF: float = Field(
        default=0.001,
        description="Ставка пени по ГК РФ: 0.1% за каждый день просрочки"
    )
    VAT_RATE: float = Field(
        default=0.20,
        description="НДС 20% (ст. 164 НК РФ)"
    )

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(__file__), ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()