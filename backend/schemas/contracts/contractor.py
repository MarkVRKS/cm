from typing import Optional
from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class ContractorContractSchema(BaseContractSchema):
    """
    Договор подряда (гл. 37 ГК РФ).
    Отличие от услуг: результат подряда — овеществлённый объект (сайт, ремонт, конструкция).
    Сторона №1 — Заказчик.
    Сторона №2 — Подрядчик.
    """
    work_description: str = Field(
        ...,
        description="Описание работ: что именно должен создать/построить/изготовить Подрядчик",
        min_length=10,
        max_length=3000,
    )
    work_result: str = Field(
        ...,
        description="Описание ожидаемого результата работ (что передаётся Заказчику)",
        min_length=5,
        max_length=1000,
    )
    total_cost: float = Field(
        ...,
        description="Цена подряда — полная стоимость работ в рублях",
        gt=0,
    )
    prepayment_amount: float = Field(
        default=0.0,
        description="Авансовый платёж для начала работ",
        ge=0,
    )
    start_date: str = Field(
        ...,
        description="Дата начала выполнения работ в формате ДД.ММ.ГГГГ"
    )
    completion_date: str = Field(
        ...,
        description="Дата окончания и сдачи результата работ в формате ДД.ММ.ГГГГ"
    )
    acceptance_period_days: int = Field(
        default=5,
        description="Срок приёмки результата работ Заказчиком в рабочих днях",
        gt=0,
        le=30,
    )
    materials_supplier: str = Field(
        default="Подрядчик",
        description="Кто предоставляет материалы для работ: «Заказчик» или «Подрядчик»"
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за каждый день просрочки сдачи работ или оплаты",
        gt=0,
        le=0.05,
    )
    defects_warranty_months: int = Field(
        default=12,
        description="Гарантийный срок на устранение скрытых дефектов в месяцах",
        ge=0,
        le=60,
    )
    subcontract_allowed: bool = Field(
        default=False,
        description="Разрешено ли Подрядчику привлекать субподрядчиков"
    )

    @field_validator("prepayment_amount")
    @classmethod
    def validate_prepayment(cls, v: float, info) -> float:
        total = info.data.get("total_cost")
        if total is not None and v >= total:
            raise ValueError("Аванс не может быть равен или превышать полную стоимость подряда")
        return v