import io
import urllib.parse
from dataclasses import dataclass

from fastapi.responses import StreamingResponse

from schemas.common import ContractType, BaseContractSchema
from services.document_builders.factory import contract_factory


@dataclass
class GeneratedDocument:
    """
    Value Object: результат генерации документа.
    Содержит бинарный поток и метаданные для HTTP-ответа.
    """
    stream: io.BytesIO
    filename: str
    media_type: str = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"

    def to_streaming_response(self) -> StreamingResponse:
        """Конвертирует результат в FastAPI StreamingResponse"""
        encoded_filename = urllib.parse.quote(self.filename)
        return StreamingResponse(
            self.stream,
            media_type=self.media_type,
            headers={
                "Content-Disposition": f"attachment; filename*=UTF-8''{encoded_filename}",
                "Access-Control-Expose-Headers": "Content-Disposition",
                "X-Document-Type": self.filename,
            },
        )


class ContractService:
    """
    Сервис бизнес-логики генерации договоров.
    
    Ответственности этого слоя:
    1. Делегирование генерации в ContractFactory
    2. Формирование правильного имени файла (русский, RFC-5987)
    3. Создание streaming HTTP-ответа
    4. Изоляция роутера от деталей генерации документов
    
    Роутер вызывает только generate() и получает готовый StreamingResponse.
    """

    # Карта человекочитаемых префиксов имён файлов
    _FILE_PREFIX_MAP: dict[ContractType, str] = {
        ContractType.SERVICES: "Договор_услуг",
        ContractType.NDA: "Соглашение_NDA",
        ContractType.SUPPLY: "Договор_поставки",
        ContractType.RENT: "Договор_найма",
        ContractType.CONTRACTOR: "Договор_подряда",
        ContractType.LOAN: "Договор_займа",
        ContractType.AGENCY: "Агентский_договор",
        ContractType.COPYRIGHT_ORDER: "Договор_авт_заказа",
        ContractType.EMPLOYMENT: "Трудовой_договор",
        ContractType.PUBLIC_OFFER: "Публичная_оферта",
    }

    def generate(
        self,
        contract_type: ContractType,
        data: BaseContractSchema,
    ) -> StreamingResponse:
        """
        Точка входа из роутера.
        
        1. Делегирует генерацию файла в ContractFactory (Infrastructure Layer)
        2. Формирует имя файла
        3. Возвращает StreamingResponse

        Args:
            contract_type: Тип договора
            data:          Провалидированная схема данных

        Returns:
            StreamingResponse с .docx файлом
        """
        stream = contract_factory.build(contract_type, data)
        filename = self._build_filename(contract_type, data)

        document = GeneratedDocument(stream=stream, filename=filename)
        return document.to_streaming_response()

    def _build_filename(
        self,
        contract_type: ContractType,
        data: BaseContractSchema,
    ) -> str:
        """
        Формирует человекочитаемое и безопасное имя файла.
        Формат: {Тип}_{Сторона1}_{Сторона2}_{ДатаНомер}.docx
        """
        prefix = self._FILE_PREFIX_MAP.get(contract_type, "Договор")

        # Безопасные части имён сторон (без спецсимволов, max 12 chars)
        p1_safe = self._sanitize_party_name(data.party_one.name)
        p2_safe = self._sanitize_party_name(data.party_two.name)

        date_str = data.contract_date.strftime("%Y%m%d")
        number_suffix = data.contract_number or date_str

        return f"{prefix}_{p1_safe}_{p2_safe}_{number_suffix}.docx"

    @staticmethod
    def _sanitize_party_name(name: str, max_length: int = 12) -> str:
        """Очищает имя контрагента для использования в имени файла"""
        safe = (
            name
            .replace('"', "")
            .replace("«", "")
            .replace("»", "")
            .replace("/", "-")
            .replace("\\", "-")
            .replace(" ", "_")
        )
        return safe[:max_length]


# Синглтон сервиса для DI
contract_service = ContractService()