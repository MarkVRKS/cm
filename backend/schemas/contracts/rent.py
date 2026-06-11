from enum import Enum
from typing import Optional
from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class RentPaymentDay(int, Enum):
    """Стандартные дни оплаты аренды в месяце"""
    FIRST = 1
    FIFTH = 5
    TENTH = 10
    FIFTEENTH = 15


class RentContractSchema(BaseContractSchema):
    """
    Договор найма жилого помещения (гл. 35 ГК РФ).
    Сторона №1 — Наймодатель (собственник).
    Сторона №2 — Наниматель (арендатор).
    """
    property_address: str = Field(
        ...,
        description="Полный адрес сдаваемого жилого помещения",
        min_length=10,
        max_length=500,
    )
    property_area_sqm: float = Field(
        ...,
        description="Общая площадь помещения в квадратных метрах",
        gt=0,
        le=10_000,
    )
    monthly_rent: float = Field(
        ...,
        description="Ежемесячная арендная плата в рублях",
        gt=0,
    )
    security_deposit: float = Field(
        default=0.0,
        description="Страховой депозит (обеспечительный платёж) в рублях",
        ge=0,
    )
    rent_start_date: str = Field(
        ...,
        description="Дата начала аренды в формате ДД.ММ.ГГГГ"
    )
    rent_duration_months: int = Field(
        ...,
        description="Срок найма в месяцах (для краткосрочных — до 12 мес.)",
        gt=0,
        le=120,
    )
    payment_day: int = Field(
        default=10,
        description="День месяца, до которого вносится арендная плата",
        ge=1,
        le=28,
    )
    utilities_included: bool = Field(
        default=False,
        description="True — коммунальные платежи включены в арендную плату"
    )
    number_of_residents: Optional[int] = Field(
        default=None,
        description="Максимальное количество проживающих (None — не ограничено)",
        ge=1,
        le=20,
    )
    pets_allowed: bool = Field(
        default=False,
        description="Разрешено ли содержание домашних животных"
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за день просрочки арендной платы",
        gt=0,
        le=0.05,
    )