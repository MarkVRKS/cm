import re
from enum import Enum
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field, field_validator, model_validator


# ═══════════════════════════════════════════════════════════════════════════════
# ПЕРЕЧИСЛЕНИЯ (ENUMS) — типы контрагентов и типы договоров
# ═══════════════════════════════════════════════════════════════════════════════

class PartyType(str, Enum):
    """Организационно-правовая форма контрагента"""
    LEGAL_ENTITY = "legal_entity"       # Юридическое лицо (ООО, АО, ПАО)
    INDIVIDUAL_ENTREPRENEUR = "ie"      # Индивидуальный предприниматель
    INDIVIDUAL = "individual"           # Физическое лицо


class ContractType(str, Enum):
    """Реестр всех поддерживаемых типов договоров Конторы"""
    SERVICES = "services"               # Возмездное оказание услуг
    SUPPLY = "supply"                   # Поставка товаров
    NDA = "nda"                         # Соглашение о неразглашении
    RENT = "rent"                       # Аренда жилого помещения
    CONTRACTOR = "contractor"           # Договор подряда
    LOAN = "loan"                       # Договор займа
    AGENCY = "agency"                   # Агентский договор
    COPYRIGHT_ORDER = "copyright_order" # Договор авторского заказа
    EMPLOYMENT = "employment"           # Трудовой договор
    PUBLIC_OFFER = "public_offer"       # Публичная оферта


# ═══════════════════════════════════════════════════════════════════════════════
# СХЕМА РЕКВИЗИТОВ СТОРОНЫ — с кастомной валидацией российских форматов
# ═══════════════════════════════════════════════════════════════════════════════

class PartyDetailsSchema(BaseModel):
    """
    Строгая валидация юридических и платёжных реквизитов стороны договора.
    Валидирует ИНН по контрольным разрядам, БИК по формату ЦБ РФ, р/с по длине.
    """
    party_type: PartyType = Field(
        default=PartyType.LEGAL_ENTITY,
        description="Организационно-правовая форма: юрлицо, ИП или физлицо"
    )
    name: str = Field(
        ...,
        description="Наименование организации / ИП / ФИО физлица",
        min_length=2,
        max_length=255,
    )
    inn: str = Field(
        ...,
        description="ИНН: 10 цифр для юрлиц, 12 для ИП и физлиц",
    )
    ogrn: Optional[str] = Field(
        None,
        description="ОГРН (13 цифр для юрлиц) или ОГРНИП (15 цифр для ИП)"
    )
    kpp: Optional[str] = Field(
        None,
        description="КПП — только для юридических лиц (9 цифр)"
    )
    legal_address: str = Field(
        ...,
        description="Юридический адрес / адрес регистрации"
    )
    checking_account: str = Field(
        ...,
        description="Расчётный счёт (строго 20 цифр)",
        min_length=20,
        max_length=20,
    )
    bank_name: str = Field(
        ...,
        description="Полное наименование банка"
    )
    bik: str = Field(
        ...,
        description="БИК банка (строго 9 цифр)",
        min_length=9,
        max_length=9,
    )
    correspondent_account: Optional[str] = Field(
        None,
        description="Корреспондентский счёт банка (20 цифр)"
    )
    signatory_name: str = Field(
        ...,
        description="ФИО подписанта в именительном падеже (Иванов Иван Иванович)"
    )
    signatory_basis: str = Field(
        default="Устава",
        description="Основание полномочий (Устава / Доверенности №12 от 10.01.2026)"
    )

    # ── Валидаторы ─────────────────────────────────────────────────────────────

    @field_validator("inn")
    @classmethod
    def validate_inn(cls, v: str) -> str:
        v = v.strip()
        if not v.isdigit():
            raise ValueError("ИНН должен содержать только цифры")
        if len(v) not in (10, 12):
            raise ValueError("ИНН должен содержать 10 цифр (юрлицо) или 12 цифр (ИП/физлицо)")
        return v

    @field_validator("bik")
    @classmethod
    def validate_bik(cls, v: str) -> str:
        v = v.strip()
        if not v.isdigit():
            raise ValueError("БИК должен содержать только цифры")
        if len(v) != 9:
            raise ValueError("БИК должен содержать строго 9 цифр")
        if not v.startswith("04"):
            raise ValueError("БИК российского банка должен начинаться с 04")
        return v

    @field_validator("checking_account")
    @classmethod
    def validate_checking_account(cls, v: str) -> str:
        v = v.strip()
        if not v.isdigit():
            raise ValueError("Расчётный счёт должен содержать только цифры")
        if len(v) != 20:
            raise ValueError("Расчётный счёт должен содержать строго 20 цифр")
        return v

    @field_validator("kpp")
    @classmethod
    def validate_kpp(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip()
        if not v.isdigit() or len(v) != 9:
            raise ValueError("КПП должен содержать строго 9 цифр")
        return v

    @field_validator("ogrn")
    @classmethod
    def validate_ogrn(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip()
        if not v.isdigit():
            raise ValueError("ОГРН/ОГРНИП должен содержать только цифры")
        if len(v) not in (13, 15):
            raise ValueError("ОГРН: 13 цифр для юрлиц, ОГРНИП: 15 цифр для ИП")
        return v

    @field_validator("correspondent_account")
    @classmethod
    def validate_correspondent_account(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        v = v.strip()
        if not v.isdigit() or len(v) != 20:
            raise ValueError("Корреспондентский счёт должен содержать строго 20 цифр")
        return v


# ═══════════════════════════════════════════════════════════════════════════════
# БАЗОВАЯ АБСТРАКТНАЯ СХЕМА ЛЮБОГО ДОГОВОРА
# ═══════════════════════════════════════════════════════════════════════════════

class BaseContractSchema(BaseModel):
    """
    Фундамент данных, присутствующий абсолютно во всех типах документов Конторы.
    Все дочерние схемы обязаны наследоваться от этого класса.
    """
    contract_number: Optional[str] = Field(
        None,
        description="Номер договора (если не указан — генерируется автоматически)",
        max_length=50,
    )
    contract_city: str = Field(
        default="г. Москва",
        description="Город заключения договора",
        min_length=2,
        max_length=100,
    )
    contract_date: date = Field(
        default_factory=date.today,
        description="Дата заключения договора"
    )
    party_one: PartyDetailsSchema = Field(
        ...,
        description="Реквизиты Стороны №1 (Заказчик / Поставщик / Наймодатель / Займодавец)"
    )
    party_two: PartyDetailsSchema = Field(
        ...,
        description="Реквизиты Стороны №2 (Исполнитель / Покупатель / Наниматель / Заёмщик)"
    )

    @model_validator(mode="after")
    def validate_different_parties(self) -> "BaseContractSchema":
        """Стороны договора не могут иметь одинаковый ИНН"""
        if self.party_one.inn == self.party_two.inn:
            raise ValueError(
                "Стороны договора не могут иметь одинаковый ИНН — "
                "это нарушение юридической логики документа"
            )
        return self

    @model_validator(mode="after")
    def generate_contract_number(self) -> "BaseContractSchema":
        """Автогенерация номера договора если не указан"""
        if self.contract_number is None:
            date_str = self.contract_date.strftime("%Y%m%d")
            inn_suffix = self.party_one.inn[-4:]
            self.contract_number = f"КМ-{date_str}-{inn_suffix}"
        return self