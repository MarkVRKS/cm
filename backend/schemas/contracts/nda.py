from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class NDAContractSchema(BaseContractSchema):
    """
    Соглашение о конфиденциальности и неразглашении информации (NDA).
    Базируется на нормах гл. 75 ГК РФ и ФЗ «О коммерческой тайне» №98-ФЗ.
    """
    confidential_definition: str = Field(
        default=(
            "Любая техническая, финансовая, коммерческая информация, "
            "исходный код программного обеспечения и базы данных, "
            "передаваемые в рамках сотрудничества Сторон."
        ),
        description="Чёткое определение того, что признаётся конфиденциальной информацией",
        min_length=20,
        max_length=2000,
    )
    confidentiality_duration_years: int = Field(
        default=3,
        description="Срок действия режима конфиденциальности после расторжения (в годах)",
        gt=0,
        le=25,
    )
    breach_fine: float = Field(
        ...,
        description="Фиксированный штраф в рублях за каждый доказанный факт разглашения",
        ge=0,
    )
    cover_third_parties: bool = Field(
        default=True,
        description="True — обязательство распространяется на работников и подрядчиков стороны"
    )
    return_materials_on_termination: bool = Field(
        default=True,
        description="True — при расторжении принимающая сторона возвращает все носители информации"
    )

    @field_validator("breach_fine")
    @classmethod
    def validate_fine_is_meaningful(cls, v: float) -> float:
        if v < 10_000:
            raise ValueError(
                "Штраф за разглашение менее 10 000 рублей лишён юридического смысла"
            )
        return v