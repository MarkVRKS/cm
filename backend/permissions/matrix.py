from schemas.common import ContractType
from schemas.auth import FamilyRole


# ═══════════════════════════════════════════════════════════════════════════════
# РОЛЕВАЯ МАТРИЦА ДОСТУПА К ТИПАМ ДОГОВОРОВ
# Ключ — тип договора, значение — минимальная роль для доступа.
# Логика: если роль пользователя >= минимальной роли в матрице → доступ разрешён.
# ═══════════════════════════════════════════════════════════════════════════════

CONTRACT_ACCESS_MATRIX: dict[ContractType, FamilyRole] = {
    # Базовые документы — доступны всем членам (включая ассоциатов)
    ContractType.SERVICES: FamilyRole.ASSOCIATE,
    ContractType.NDA: FamilyRole.ASSOCIATE,

    # Расширенные — для солдат и выше
    ContractType.SUPPLY: FamilyRole.SOLDIER,
    ContractType.CONTRACTOR: FamilyRole.SOLDIER,
    ContractType.RENT: FamilyRole.SOLDIER,
    ContractType.AGENCY: FamilyRole.SOLDIER,

    # Сложные юридические конструкции — для капо и выше
    ContractType.LOAN: FamilyRole.CAPO,
    ContractType.COPYRIGHT_ORDER: FamilyRole.CAPO,
    ContractType.PUBLIC_OFFER: FamilyRole.CAPO,

    # Трудовой договор — только для консильери и дона (HR-операции Семьи)
    ContractType.EMPLOYMENT: FamilyRole.CONSIGLIERE,
}


def get_required_role(contract_type: ContractType) -> FamilyRole:
    """
    Возвращает минимально необходимую роль для генерации указанного типа договора.
    Если тип не найден в матрице — требует максимальных привилегий (DON).
    """
    return CONTRACT_ACCESS_MATRIX.get(contract_type, FamilyRole.DON)


def can_access_contract(user_role: FamilyRole, contract_type: ContractType) -> bool:
    """
    Проверяет, имеет ли пользователь с данной ролью доступ к генерации договора.
    Используется в DI-зависимостях FastAPI.
    """
    from schemas.auth import ROLE_HIERARCHY
    required = get_required_role(contract_type)
    user_level = ROLE_HIERARCHY.get(user_role, 0)
    required_level = ROLE_HIERARCHY.get(required, 999)
    return user_level >= required_level


def get_accessible_contracts(user_role: FamilyRole) -> list[ContractType]:
    """
    Возвращает список типов договоров, доступных пользователю с данной ролью.
    Используется для отображения меню на фронтенде.
    """
    return [
        contract_type
        for contract_type in ContractType
        if can_access_contract(user_role, contract_type)
    ]