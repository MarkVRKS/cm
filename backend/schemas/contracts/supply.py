from enum import Enum
from typing import Optional
from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class DeliveryBasis(str, Enum):
    """Базис поставки (условия перехода права собственности и рисков)"""
    EXW = "EXW"          # Самовывоз со склада поставщика
    FCA = "FCA"          # Франко-перевозчик
    DAP = "DAP"          # Поставка в место назначения
    DDP = "DDP"          # Поставка с оплатой пошлин


class SupplyContractSchema(BaseContractSchema):
    """
    Договор поставки товаров (§ 3 гл. 30 ГК РФ).
    Используется для: поставки оборудования, материалов, готовой продукции.
    """
    goods_description: str = Field(
        ...,
        description="Наименование, характеристики и количество товара (со ссылкой на Спецификацию)",
        min_length=10,
        max_length=3000,
    )
    total_cost: float = Field(
        ...,
        description="Общая стоимость партии товара в рублях",
        gt=0,
    )
    prepayment_percent: int = Field(
        default=30,
        description="Процент предоплаты от общей суммы (0–100%)",
        ge=0,
        le=100,
    )
    delivery_deadline_days: int = Field(
        ...,
        description="Срок поставки в рабочих днях с момента оплаты",
        gt=0,
        le=730,
    )
    delivery_address: str = Field(
        ...,
        description="Адрес доставки/получения товара",
        min_length=5,
    )
    delivery_basis: DeliveryBasis = Field(
        default=DeliveryBasis.DAP,
        description="Базис поставки: кто несёт транспортные расходы"
    )
    warranty_months: Optional[int] = Field(
        default=None,
        description="Гарантийный срок на товар в месяцах (None — не предусмотрен)",
        ge=0,
        le=120,
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за день просрочки поставки или оплаты",
        gt=0,
        le=0.05,
    )
    vat_included: bool = Field(
        default=True,
        description="True — стоимость товара включает НДС 20%"
    )