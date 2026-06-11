from typing import Optional
from pydantic import Field, field_validator, HttpUrl
from schemas.common import BaseContractSchema


class PublicOfferSchema(BaseContractSchema):
    """
    Публичная оферта (ст. 435, 437 ГК РФ).
    Является официальным предложением неограниченному кругу лиц.
    В этом документе Сторона №2 (party_two) — это абстрактный «Акцептант» и может
    заполняться шаблонными данными компании-оператора (те же реквизиты, что и party_one).
    """
    service_name: str = Field(
        ...,
        description="Наименование продукта / услуги, на которую распространяется оферта",
        min_length=2,
        max_length=255,
    )
    service_description: str = Field(
        ...,
        description="Подробное описание предмета оферты: что получает Акцептант",
        min_length=20,
        max_length=5000,
    )
    price: float = Field(
        ...,
        description="Стоимость предмета оферты в рублях (для фиксированных тарифов)",
        gt=0,
    )
    price_description: str = Field(
        default="согласно действующему прайс-листу на сайте Оферента",
        description="Описание ценообразования (для нефиксированных цен)",
        max_length=500,
    )
    payment_terms: str = Field(
        default="100% предоплата в момент акцепта оферты",
        description="Условия и порядок оплаты",
        max_length=1000,
    )
    acceptance_method: str = Field(
        default=(
            "Акцепт оферты осуществляется путём оплаты счёта, "
            "нажатия кнопки «Оплатить» на сайте или подписания настоящей оферты."
        ),
        description="Способ акцепта (как принять оферту)",
        max_length=1000,
    )
    offer_valid_until: Optional[str] = Field(
        default=None,
        description="Срок действия оферты в формате ДД.ММ.ГГГГ (None = бессрочная)",
    )
    website_url: Optional[str] = Field(
        default=None,
        description="URL сайта Оферента, где размещена оферта",
        max_length=500,
    )
    refund_policy: str = Field(
        default=(
            "Возврат денежных средств осуществляется в случаях, "
            "предусмотренных законодательством РФ о защите прав потребителей."
        ),
        description="Политика возврата средств",
        max_length=2000,
    )
    dispute_resolution: str = Field(
        default="Арбитражный суд г. Москвы",
        description="Орган для разрешения споров",
        max_length=255,
    )
    governing_law: str = Field(
        default="Законодательство Российской Федерации",
        description="Применимое право",
        max_length=255,
    )
    personal_data_consent: bool = Field(
        default=True,
        description=(
            "True — оферта содержит пункт о согласии Акцептанта "
            "на обработку персональных данных (ФЗ-152)"
        )
    )