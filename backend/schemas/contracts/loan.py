from enum import Enum
from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class LoanRepaymentSchedule(str, Enum):
    """Порядок возврата займа"""
    LUMP_SUM = "lump_sum"           # Единовременно в конце срока
    MONTHLY = "monthly"             # Ежемесячными равными платежами
    QUARTERLY = "quarterly"         # Ежеквартально


class LoanContractSchema(BaseContractSchema):
    """
    Договор займа (гл. 42, § 1 ГК РФ).
    Может быть процентным или беспроцентным.
    Сторона №1 — Займодавец.
    Сторона №2 — Заёмщик.
    """
    loan_amount: float = Field(
        ...,
        description="Сумма займа в рублях",
        gt=0,
    )
    interest_rate: float = Field(
        default=0.0,
        description="Процентная ставка в год (0.0 = беспроцентный заём)",
        ge=0.0,
        le=365.0,
    )
    is_interest_free: bool = Field(
        default=False,
        description=(
            "True — явно указывает что заём беспроцентный (ст. 809 ГК РФ). "
            "При False и interest_rate=0 ставка = ключевой ставке ЦБ РФ"
        )
    )
    loan_term_days: int = Field(
        ...,
        description="Срок займа в календарных днях",
        gt=0,
        le=3650,
    )
    repayment_schedule: LoanRepaymentSchedule = Field(
        default=LoanRepaymentSchedule.LUMP_SUM,
        description="Порядок возврата суммы займа"
    )
    loan_purpose: str = Field(
        default="на нужды Заёмщика",
        description="Целевое назначение займа (для целевых займов по ст. 814 ГК РФ)",
        max_length=500,
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за день просрочки возврата займа",
        gt=0,
        le=0.05,
    )
    early_repayment_allowed: bool = Field(
        default=True,
        description="Разрешено ли досрочное погашение займа без согласия Займодавца"
    )

    @field_validator("interest_rate")
    @classmethod
    def validate_interest_consistency(cls, v: float, info) -> float:
        is_free = info.data.get("is_interest_free", False)
        if is_free and v > 0:
            raise ValueError(
                "Противоречие: is_interest_free=True, но указана процентная ставка > 0. "
                "Установите interest_rate=0 для беспроцентного займа."
            )
        return v