import io
from typing import Any

from schemas.common import ContractType, BaseContractSchema
from services.document_builders.base import BaseDocumentBuilder


class ContractFactory:
    """
    Фабрика документов — центральный диспетчер паттерна Factory Method + Strategy.
    
    Хранит реестр: ContractType → экземпляр конкретного строителя.
    Строители создаются лениво (lazy) при первом обращении и кешируются.
    
    Добавление нового типа договора = добавление одной записи в _registry.
    Ни один из существующих строителей не затрагивается — Open/Closed Principle.
    """

    def __init__(self) -> None:
        # Реестр строителей: ContractType → ClassName (строка для lazy import)
        # Lazy import критичен: не загружаем python-docx для всех типов при старте.
        self._registry: dict[ContractType, str] = {
            ContractType.SERVICES: "services.document_builders.services_builder.ServicesDocumentBuilder",
            ContractType.NDA: "services.document_builders.nda_builder.NDADocumentBuilder",
            ContractType.SUPPLY: "services.document_builders.supply_builder.SupplyDocumentBuilder",
            ContractType.RENT: "services.document_builders.rent_builder.RentDocumentBuilder",
            ContractType.CONTRACTOR: "services.document_builders.contractor_builder.ContractorDocumentBuilder",
            ContractType.LOAN: "services.document_builders.loan_builder.LoanDocumentBuilder",
            ContractType.AGENCY: "services.document_builders.agency_builder.AgencyDocumentBuilder",
            ContractType.COPYRIGHT_ORDER: "services.document_builders.copyright_order_builder.CopyrightOrderDocumentBuilder",
            ContractType.EMPLOYMENT: "services.document_builders.employment_builder.EmploymentDocumentBuilder",
            ContractType.PUBLIC_OFFER: "services.document_builders.offer_builder.OfferDocumentBuilder",
        }
        # Кеш инстансов строителей (синглтон-per-type)
        self._instances: dict[ContractType, BaseDocumentBuilder] = {}

    def _get_builder(self, contract_type: ContractType) -> BaseDocumentBuilder:
        """
        Возвращает кешированный экземпляр строителя для данного типа договора.
        При первом обращении импортирует класс и создаёт экземпляр.
        """
        if contract_type not in self._instances:
            class_path = self._registry.get(contract_type)
            if class_path is None:
                raise ValueError(
                    f"Строитель для типа договора «{contract_type.value}» не зарегистрирован в Фабрике. "
                    f"Доступные типы: {[ct.value for ct in self._registry]}"
                )
            module_path, class_name = class_path.rsplit(".", 1)
            import importlib
            module = importlib.import_module(module_path)
            builder_class = getattr(module, class_name)
            self._instances[contract_type] = builder_class()

        return self._instances[contract_type]

    def build(self, contract_type: ContractType, data: BaseContractSchema) -> io.BytesIO:
        """
        Основной метод Фабрики: принимает тип договора и данные → возвращает бинарный поток .docx.
        
        Args:
            contract_type: Тип договора из перечисления ContractType
            data:          Провалидированная Pydantic-схема договора
            
        Returns:
            io.BytesIO — бинарный поток готового .docx документа
            
        Raises:
            ValueError: Если тип договора не зарегистрирован в Фабрике
        """
        builder = self._get_builder(contract_type)
        return builder.generate(data)

    def get_registered_types(self) -> list[ContractType]:
        """Возвращает список всех зарегистрированных типов договоров"""
        return list(self._registry.keys())


# Синглтон фабрики — создаётся один раз при старте приложения
contract_factory = ContractFactory()