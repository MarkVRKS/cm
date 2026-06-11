from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH

from services.document_builders.base import BaseDocumentBuilder
from schemas.contracts.supply import SupplyContractSchema


class SupplyDocumentBuilder(BaseDocumentBuilder[SupplyContractSchema]):
    """Стратегия: Договор поставки товаров (§ 3 гл. 30 ГК РФ)"""

    def build_body(self, doc: Document, data: SupplyContractSchema) -> None:
        self._add_document_title(doc, "ДОГОВОР ПОСТАВКИ ТОВАРОВ")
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
            party_one_role="Поставщик",
            party_two_name=data.party_two.name,
            party_two_signatory=data.party_two.signatory_name,
            party_two_basis=data.party_two.signatory_basis,
            party_two_role="Покупатель",
        )

        self._add_section_title(doc, "1. ПРЕДМЕТ ДОГОВОРА")
        self._add_paragraph(
            doc,
            f"1.1. Поставщик обязуется передать в собственность Покупателя, а Покупатель "
            f"обязуется принять и оплатить следующий товар: {data.goods_description}."
        )
        self._add_paragraph(
            doc,
            f"1.2. Товар поставляется по адресу: {data.delivery_address}."
        )
        self._add_paragraph(
            doc,
            f"1.3. Базис поставки: {data.delivery_basis.value}."
        )

        self._add_section_title(doc, "2. СТОИМОСТЬ ТОВАРА И ПОРЯДОК РАСЧЁТОВ")
        vat_str = "в том числе НДС 20%" if data.vat_included else "НДС не облагается"
        self._add_paragraph(
            doc,
            f"2.1. Общая стоимость товара по настоящему Договору составляет "
            f"{data.total_cost:,.2f} рублей 00 копеек РФ ({vat_str})."
        )
        if data.prepayment_percent > 0:
            prepayment_sum = data.total_cost * data.prepayment_percent / 100
            self._add_paragraph(
                doc,
                f"2.2. Покупатель выплачивает Поставщику предоплату в размере "
                f"{data.prepayment_percent}% ({prepayment_sum:,.2f} рублей) "
                f"в течение 3 (трёх) рабочих дней с даты подписания настоящего Договора."
            )
            self._add_paragraph(
                doc,
                f"2.3. Оставшиеся {100 - data.prepayment_percent}% стоимости оплачиваются "
                f"Покупателем в течение 5 (пяти) рабочих дней после приёмки товара."
            )
        else:
            self._add_paragraph(
                doc,
                "2.2. Оплата производится Покупателем в полном объёме в течение 5 (пяти) "
                "рабочих дней после приёмки товара и подписания накладной."
            )

        self._add_section_title(doc, "3. СРОКИ И ПОРЯДОК ПОСТАВКИ")
        self._add_paragraph(
            doc,
            f"3.1. Поставщик обязуется поставить товар в течение {data.delivery_deadline_days} "
            f"рабочих дней с момента получения предоплаты (или подписания Договора при "
            f"постоплате)."
        )
        self._add_paragraph(
            doc,
            "3.2. Приёмка товара осуществляется по количеству и качеству в присутствии "
            "представителей обеих Сторон. Факт передачи подтверждается Товарной накладной "
            "(форма ТОРГ-12)."
        )
        if data.warranty_months:
            self._add_paragraph(
                doc,
                f"3.3. Гарантийный срок на товар составляет {data.warranty_months} месяцев "
                f"с момента передачи Покупателю."
            )

        self._add_section_title(doc, "4. ОТВЕТСТВЕННОСТЬ СТОРОН")
        penalty_pct = data.penalty_rate * 100
        self._add_paragraph(
            doc,
            f"4.1. За просрочку поставки Поставщик уплачивает пеню {penalty_pct:.1f}% "
            f"от стоимости не поставленного в срок товара за каждый день просрочки."
        )
        self._add_paragraph(
            doc,
            f"4.2. За просрочку оплаты Покупатель уплачивает пеню {penalty_pct:.1f}% "
            f"от неоплаченной суммы за каждый день просрочки."
        )

        self._add_section_title(doc, "5. РАЗРЕШЕНИЕ СПОРОВ")
        self._add_paragraph(
            doc,
            "5.1. Споры разрешаются путём переговоров, при недостижении соглашения — "
            "в Арбитражном суде по месту нахождения Ответчика."
        )

        self._add_section_title(doc, "6. ЗАКЛЮЧИТЕЛЬНЫЕ ПОЛОЖЕНИЯ")
        self._add_paragraph(
            doc,
            "6.1. Договор вступает в силу с момента подписания и действует до полного "
            "исполнения обязательств. Составлен в двух равнозначных экземплярах."
        )

        self._add_signatures_table(
            doc,
            party_one_role="Поставщик",
            party_two_role="Покупатель",
            party_one=data.party_one,
            party_two=data.party_two,
        )