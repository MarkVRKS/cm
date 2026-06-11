from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class ServicesContractSchema(BaseContractSchema):
    """
    Договор возмездного оказания услуг (гл. 39 ГК РФ).
    Используется для: разработки, дизайна, маркетинга, копирайтинга, контента.
    """
    services_scope: str = Field(
        ...,
        description="Подробный перечень оказываемых услуг или техническое задание",
        min_length=10,
        max_length=2000,
    )
    total_cost: float = Field(
        ...,
        description="Общая стоимость услуг в рублях РФ",
        gt=0,
    )
    prepayment_amount: float = Field(
        default=0.0,
        description="Сумма аванса/предоплаты. 0 — означает оплату полностью по факту",
        ge=0,
    )
    deadline_days: int = Field(
        ...,
        description="Срок выполнения услуг в календарных днях",
        gt=0,
        le=3650,
    )
    penalty_rate: float = Field(
        default=0.001,
        description="Пеня за день просрочки (0.001 = 0.1% — стандарт ГК РФ)",
        gt=0,
        le=0.05,
    )
    vat_included: bool = Field(
        default=False,
        description="True — стоимость включает НДС 20%; False — НДС не облагается"
    )

    @field_validator("prepayment_amount")
    @classmethod
    def prepayment_must_be_less_than_total(cls, v: float, info) -> float:
        total = info.data.get("total_cost")
        if total is not None and v >= total:
            raise ValueError(
                "Аванс не может быть равен или превышать общую стоимость услуг"
            )
        return v