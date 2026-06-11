from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH

from services.document_builders.base import BaseDocumentBuilder
from schemas.contracts.rent import RentContractSchema


class RentDocumentBuilder(BaseDocumentBuilder[RentContractSchema]):
    """Стратегия: Договор найма жилого помещения (гл. 35 ГК РФ)"""

    def build_body(self, doc: Document, data: RentContractSchema) -> None:
        self._add_document_title(doc, "ДОГОВОР НАЙМА ЖИЛОГО ПОМЕЩЕНИЯ")
        self._add_paragraph(
            doc, f"№ {data.contract_number}",
            align=WD_ALIGN_PARAGRAPH.CENTER, first_line_indent=False,
        )
        self._add_meta_line(doc, data.contract_city, data.contract_date.strftime("%d.%m.%Y"))

        self._add_preamble(
            doc,
            party_one_name=data.party_one.name,
            party_one_signatory=data.party_one.signatory_name,
            party_one_basis=data.party_one.signatory_basis,
            party_one_role="Наймодатель",
            party_two_name=data.party_two.name,
            party_two_signatory=data.party_two.signatory_name,
            party_two_basis=data.party_two.signatory_basis,
            party_two_role="Наниматель",
        )

        self._add_section_title(doc, "1. ПРЕДМЕТ ДОГОВОРА")
        self._add_paragraph(
            doc,
            f"1.1. Наймодатель предоставляет Нанимателю во временное пользование за плату "
            f"жилое помещение, расположенное по адресу: {data.property_address}, "
            f"общей площадью {data.property_area_sqm} кв.м."
        )
        self._add_paragraph(
            doc,
            f"1.2. Срок найма: с {data.rent_start_date} сроком на "
            f"{data.rent_duration_months} месяцев."
        )
        if data.number_of_residents:
            self._add_paragraph(
                doc,
                f"1.3. В помещении вправе проживать не более {data.number_of_residents} человек."
            )
        pets_clause = (
            "1.4. Содержание домашних животных в помещении разрешено."
            if data.pets_allowed
            else "1.4. Содержание домашних животных в помещении без предварительного "
                 "письменного согласия Наймодателя запрещено."
        )
        self._add_paragraph(doc, pets_clause)

        self._add_section_title(doc, "2. РАЗМЕР И ПОРЯДОК ОПЛАТЫ")
        self._add_paragraph(
            doc,
            f"2.1. Ежемесячная плата за найм составляет {data.monthly_rent:,.2f} рублей."
        )
        self._add_paragraph(
            doc,
            f"2.2. Оплата вносится ежемесячно до {data.payment_day}-го числа текущего месяца "
            f"путём перевода на реквизиты Наймодателя."
        )
        if data.security_deposit > 0:
            self._add_paragraph(
                doc,
                f"2.3. При заключении настоящего Договора Наниматель вносит обеспечительный "
                f"депозит в размере {data.security_deposit:,.2f} рублей. Депозит возвращается "
                f"в течение 10 дней после прекращения Договора при отсутствии претензий."
            )
        utilities_clause = (
            "2.4. Коммунальные платежи включены в арендную плату и оплачиваются Наймодателем."
            if data.utilities_included
            else "2.4. Коммунальные платежи (электроэнергия, вода, интернет и иные) оплачиваются "
                 "Нанимателем самостоятельно сверх арендной платы."
        )
        self._add_paragraph(doc, utilities_clause)

        self._add_section_title(doc, "3. ПРАВА И ОБЯЗАННОСТИ СТОРОН")
        self._add_paragraph(
            doc,
            "3.1. Наймодатель обязан: передать помещение в надлежащем состоянии; "
            "обеспечить Нанимателю пользование помещением на весь срок Договора; "
            "производить капитальный ремонт за свой счёт."
        )
        self._add_paragraph(
            doc,
            "3.2. Наниматель обязан: использовать помещение только для проживания; "
            "своевременно вносить арендную плату; поддерживать помещение в надлежащем состоянии; "
            "производить текущий ремонт за свой счёт; не производить перепланировку без согласия."
        )

        self._add_section_title(doc, "4. ОТВЕТСТВЕННОСТЬ СТОРОН")
        penalty_pct = data.penalty_rate * 100
        self._add_paragraph(
            doc,
            f"4.1. За просрочку внесения арендной платы Наниматель уплачивает пеню "
            f"{penalty_pct:.1f}% от просроченной суммы за каждый день просрочки."
        )

        self._add_section_title(doc, "5. РАСТОРЖЕНИЕ ДОГОВОРА")
        self._add_paragraph(
            doc,
            "5.1. Договор может быть расторгнут в одностороннем порядке при письменном "
            "уведомлении другой Стороны не позднее чем за 30 (тридцать) дней."
        )
        self._add_paragraph(
            doc,
            "5.2. Наймодатель вправе потребовать досрочного расторжения при систематической "
            "(2+ раза) просрочке оплаты или использовании помещения не по назначению."
        )

        self._add_section_title(doc, "6. ЗАКЛЮЧИТЕЛЬНЫЕ ПОЛОЖЕНИЯ")
        self._add_paragraph(
            doc,
            "6.1. Договор составлен в двух экземплярах, имеющих равную юридическую силу. "
            "Передача помещения оформляется Актом приёма-передачи, являющимся неотъемлемой "
            "частью настоящего Договора."
        )

        self._add_signatures_table(
            doc,
            party_one_role="Наймодатель",
            party_two_role="Наниматель",
            party_one=data.party_one,
            party_two=data.party_two,
        )