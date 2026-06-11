from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from core.dependencies import get_current_user, contract_access_guard
from schemas.auth import UserContext, FamilyRole
from schemas.common import ContractType
from schemas.contracts import (
    ServicesContractSchema,
    NDAContractSchema,
    SupplyContractSchema,
    RentContractSchema,
    ContractorContractSchema,
    LoanContractSchema,
    AgencyContractSchema,
    CopyrightOrderSchema,
    EmploymentContractSchema,
    PublicOfferSchema,
)
from services.contract_service import contract_service
from permissions.matrix import get_accessible_contracts

router = APIRouter(
    prefix="/kontora",
    tags=["КОНТОРА — Генерация юридических документов"],
)


# ─── Информационные эндпоинты ─────────────────────────────────────────────────

@router.get(
    "/catalog",
    summary="Каталог доступных типов договоров для текущего пользователя",
)
async def get_available_contracts(
    user: UserContext = Depends(get_current_user),
) -> dict:
    """
    Возвращает список типов договоров, доступных пользователю согласно его роли.
    Используется фронтендом для рендеринга меню Конторы.
    """
    available = get_accessible_contracts(user.role)
    return {
        "user_role": user.role.value,
        "username": user.username,
        "is_family": user.is_family,
        "available_contracts": [ct.value for ct in available],
        "total_available": len(available),
    }


# ─── Эндпоинты генерации договоров ───────────────────────────────────────────

@router.post(
    "/generate/services",
    response_class=StreamingResponse,
    summary="Договор возмездного оказания услуг (гл. 39 ГК РФ)",
)
async def generate_services_contract(
    data: ServicesContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.SERVICES)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.SERVICES, data)


@router.post(
    "/generate/nda",
    response_class=StreamingResponse,
    summary="Соглашение о конфиденциальности (NDA / ФЗ-98)",
)
async def generate_nda_contract(
    data: NDAContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.NDA)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.NDA, data)


@router.post(
    "/generate/supply",
    response_class=StreamingResponse,
    summary="Договор поставки товаров (§ 3 гл. 30 ГК РФ)",
)
async def generate_supply_contract(
    data: SupplyContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.SUPPLY)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.SUPPLY, data)


@router.post(
    "/generate/rent",
    response_class=StreamingResponse,
    summary="Договор найма жилого помещения (гл. 35 ГК РФ)",
)
async def generate_rent_contract(
    data: RentContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.RENT)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.RENT, data)


@router.post(
    "/generate/contractor",
    response_class=StreamingResponse,
    summary="Договор подряда (гл. 37 ГК РФ)",
)
async def generate_contractor_contract(
    data: ContractorContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.CONTRACTOR)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.CONTRACTOR, data)


@router.post(
    "/generate/loan",
    response_class=StreamingResponse,
    summary="Договор займа (§ 1 гл. 42 ГК РФ)",
)
async def generate_loan_contract(
    data: LoanContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.LOAN)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.LOAN, data)


@router.post(
    "/generate/agency",
    response_class=StreamingResponse,
    summary="Агентский договор (гл. 52 ГК РФ)",
)
async def generate_agency_contract(
    data: AgencyContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.AGENCY)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.AGENCY, data)


@router.post(
    "/generate/copyright-order",
    response_class=StreamingResponse,
    summary="Договор авторского заказа (ст. 1288 ГК РФ)",
)
async def generate_copyright_order_contract(
    data: CopyrightOrderSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.COPYRIGHT_ORDER)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.COPYRIGHT_ORDER, data)


@router.post(
    "/generate/employment",
    response_class=StreamingResponse,
    summary="Трудовой договор (ст. 57 ТК РФ) — только для Консильери и Дона",
)
async def generate_employment_contract(
    data: EmploymentContractSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.EMPLOYMENT)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.EMPLOYMENT, data)


@router.post(
    "/generate/public-offer",
    response_class=StreamingResponse,
    summary="Публичная оферта (ст. 435-437 ГК РФ)",
)
async def generate_public_offer(
    data: PublicOfferSchema,
    user: UserContext = Depends(contract_access_guard(ContractType.PUBLIC_OFFER)),
) -> StreamingResponse:
    return contract_service.generate(ContractType.PUBLIC_OFFER, data)