from enum import Enum
from pydantic import Field
from schemas.common import BaseContractSchema


class RightsTransferType(str, Enum):
    """Тип передачи прав на результат творческого труда"""
    EXCLUSIVE = "exclusive"         # Исключительная лицензия / отчуждение
    NON_EXCLUSIVE = "non_exclusive" # Неисключительная лицензия
    FULL_ALIENATION = "alienation"  # Полное отчуждение исключительного права (ст. 1285 ГК РФ)


class CopyrightOrderSchema(BaseContractSchema):
    """
    Договор авторского заказа (ст. 1288 ГК РФ).
    Используется для: текстов, статей, сценариев, графики, музыки, ПО.
    Сторона №1 — Заказчик.
    Сторона №2 — Автор (физлицо или ИП).
    """
    work_type: str = Field(
        ...,
        description="Тип создаваемого произведения (статья, сценарий, программный код, дизайн)",
        min_length=3,
        max_length=255,
    )
    work_description: str = Field(
        ...,
        description="Подробное описание произведения: тема, объём, требования, ТЗ",
        min_length=20,
        max_length=5000,
    )
    total_remuneration: float = Field(
        ...,
        description="Общее вознаграждение Автора за создание произведения в рублях",
        gt=0,
    )
    prepayment_amount: float = Field(
        default=0.0,
        description="Аванс Автору до начала работы",
        ge=0,
    )
    deadline_days: int = Field(
        ...,
        description="Срок создания произведения в календарных днях",
        gt=0,
        le=730,
    )
    rights_transfer: RightsTransferType = Field(
        default=RightsTransferType.FULL_ALIENATION,
        description="Тип передачи прав: исключительная лицензия, неисключительная или отчуждение"
    )
    rights_territory: str = Field(
        default="Весь мир, без ограничений",
        description="Территория использования произведения",
        max_length=255,
    )
    rights_duration: str = Field(
        default="Весь срок действия исключительного права",
        description="Срок использования произведения Заказчиком",
        max_length=255,
    )
    moral_rights_waiver: bool = Field(
        default=False,
        description="True — Автор не возражает против изменения произведения Заказчиком"
    )
    authorship_credit: bool = Field(
        default=True,
        description="True — Заказчик обязуется указывать имя Автора при публикации"
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за нарушение сроков сдачи произведения или выплаты вознаграждения",
        gt=0,
        le=0.05,
    )