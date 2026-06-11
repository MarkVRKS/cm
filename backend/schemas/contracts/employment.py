from enum import Enum
from typing import Optional
from pydantic import Field, field_validator
from schemas.common import BaseContractSchema


class EmploymentType(str, Enum):
    """Вид трудового договора"""
    INDEFINITE = "indefinite"   # Бессрочный (основной вид по ТК РФ)
    FIXED_TERM = "fixed_term"   # Срочный (ст. 59 ТК РФ)


class WorkSchedule(str, Enum):
    """Режим рабочего времени"""
    FIVE_DAYS = "five_days"             # Пятидневная рабочая неделя 8/40ч
    SIX_DAYS = "six_days"               # Шестидневная
    FLEXIBLE = "flexible"               # Гибкий график
    REMOTE = "remote"                   # Дистанционная работа (гл. 49.1 ТК РФ)
    SHIFT = "shift"                     # Сменный график


class EmploymentContractSchema(BaseContractSchema):
    """
    Трудовой договор (ст. 57 ТК РФ).
    Сторона №1 — Работодатель.
    Сторона №2 — Работник.
    Внимание: для физлиц-работников поля checking_account и bank_name — зарплатные реквизиты.
    """
    position: str = Field(
        ...,
        description="Наименование должности согласно штатному расписанию",
        min_length=2,
        max_length=255,
    )
    department: Optional[str] = Field(
        None,
        description="Подразделение / отдел / филиал",
        max_length=255,
    )
    employment_type: EmploymentType = Field(
        default=EmploymentType.INDEFINITE,
        description="Срочный или бессрочный трудовой договор"
    )
    contract_duration_months: Optional[int] = Field(
        default=None,
        description="Срок срочного договора в месяцах (только при employment_type=FIXED_TERM)",
        ge=1,
        le=60,
    )
    salary_gross: float = Field(
        ...,
        description="Должностной оклад в рублях (gross, до вычета НДФЛ 13%)",
        gt=0,
    )
    probation_months: int = Field(
        default=3,
        description="Испытательный срок в месяцах (0 — без испытания; макс. 6 по ТК РФ)",
        ge=0,
        le=6,
    )
    work_schedule: WorkSchedule = Field(
        default=WorkSchedule.FIVE_DAYS,
        description="Режим рабочего времени"
    )
    work_start_date: str = Field(
        ...,
        description="Дата начала работы в формате ДД.ММ.ГГГГ"
    )
    annual_leave_days: int = Field(
        default=28,
        description="Ежегодный оплачиваемый отпуск в календарных днях (мин. 28 по ТК РФ)",
        ge=28,
        le=100,
    )
    job_duties: str = Field(
        ...,
        description="Перечень трудовых обязанностей работника",
        min_length=10,
        max_length=3000,
    )
    nda_clause: bool = Field(
        default=False,
        description="True — договор содержит соглашение о неразглашении коммерческой тайны"
    )
    non_compete_months: int = Field(
        default=0,
        description="Срок запрета конкуренции после увольнения в месяцах (0 — без ограничений)",
        ge=0,
        le=24,
    )

    @field_validator("contract_duration_months")
    @classmethod
    def duration_required_for_fixed_term(cls, v: Optional[int], info) -> Optional[int]:
        emp_type = info.data.get("employment_type")
        if emp_type == EmploymentType.FIXED_TERM and v is None:
            raise ValueError(
                "Для срочного трудового договора обязательно укажите срок (contract_duration_months)"
            )
        if emp_type == EmploymentType.INDEFINITE and v is not None:
            raise ValueError(
                "Для бессрочного договора не указывается срок (contract_duration_months должен быть None)"
            )
        return v