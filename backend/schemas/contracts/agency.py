from enum import Enum
from pydantic import Field
from schemas.common import BaseContractSchema


class AgencyModel(str, Enum):
    """
    Модель агентирования (ст. 1005 ГК РФ).
    Определяет от чьего имени действует агент.
    """
    ON_BEHALF_OF_PRINCIPAL = "on_behalf_of_principal"   # от имени Принципала
    ON_BEHALF_OF_AGENT = "on_behalf_of_agent"           # от своего имени


class AgencyFeeModel(str, Enum):
    """Модель вознаграждения агента"""
    FIXED = "fixed"             # Фиксированное вознаграждение
    PERCENTAGE = "percentage"   # Процент от сделки


class AgencyContractSchema(BaseContractSchema):
    """
    Агентский договор (гл. 52 ГК РФ).
    Сторона №1 — Принципал (поручает).
    Сторона №2 — Агент (исполняет поручения).
    """
    agency_scope: str = Field(
        ...,
        description="Описание юридических и фактических действий, поручаемых Агенту",
        min_length=10,
        max_length=3000,
    )
    agency_model: AgencyModel = Field(
        default=AgencyModel.ON_BEHALF_OF_PRINCIPAL,
        description="Модель агентирования: от чьего имени заключаются сделки"
    )
    territory: str = Field(
        default="На всей территории Российской Федерации",
        description="Территория, на которой Агент вправе действовать",
        max_length=500,
    )
    exclusive_rights: bool = Field(
        default=False,
        description="True — Принципал не вправе привлекать других агентов на той же территории"
    )
    fee_model: AgencyFeeModel = Field(
        default=AgencyFeeModel.PERCENTAGE,
        description="Модель агентского вознаграждения"
    )
    fee_fixed: float = Field(
        default=0.0,
        description="Фиксированное ежемесячное вознаграждение (при fee_model=FIXED)",
        ge=0,
    )
    fee_percentage: float = Field(
        default=10.0,
        description="Процент от суммы сделок Агента (при fee_model=PERCENTAGE)",
        ge=0,
        le=100,
    )
    reporting_period_days: int = Field(
        default=30,
        description="Периодичность предоставления отчётов Агента в календарных днях",
        gt=0,
        le=365,
    )
    contract_duration_months: int = Field(
        default=12,
        description="Срок действия агентского договора в месяцах (0 = бессрочный)",
        ge=0,
        le=120,
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за просрочку выплаты вознаграждения или нарушение отчётности",
        gt=0,
        le=0.05,
    )