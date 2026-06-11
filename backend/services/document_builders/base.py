import io
from abc import ABC, abstractmethod
from typing import TypeVar, Generic

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from schemas.common import BaseContractSchema

# Дженерик-тип для конкретной схемы договора
TSchema = TypeVar("TSchema", bound=BaseContractSchema)


class BaseDocumentBuilder(ABC, Generic[TSchema]):
    """
    Абстрактный строитель юридических документов.
    
    Каждый конкретный тип договора наследует этот класс и реализует
    метод build_body() — генерацию тела документа.
    
    Все общие операции форматирования (ГОСТ-поля, стили, таблицы реквизитов,
    колонтитулы) реализованы здесь и доступны всем наследникам через self.
    """

    # ── Константы форматирования (ГОСТ Р 7.0.97-2016) ──────────────────────────
    FONT_MAIN = "Times New Roman"
    FONT_SIZE_BODY = Pt(12)
    FONT_SIZE_HEADER = Pt(14)
    FONT_SIZE_SMALL = Pt(10)

    MARGIN_TOP = Inches(0.79)       # 20 мм
    MARGIN_BOTTOM = Inches(0.79)    # 20 мм
    MARGIN_LEFT = Inches(1.18)      # 30 мм (поле для подшивки)
    MARGIN_RIGHT = Inches(0.59)     # 15 мм

    LINE_SPACING = 1.15
    SPACE_AFTER_BODY = Pt(6)
    SPACE_AFTER_SECTION = Pt(12)

    # ── Публичный интерфейс ─────────────────────────────────────────────────────

    def generate(self, data: TSchema) -> io.BytesIO:
        """
        Точка входа: инициализирует документ, применяет стили,
        вызывает build_body() и возвращает бинарный поток.
        
        Этот метод финальный — наследники переопределяют только build_body().
        """
        document = Document()
        self._apply_page_setup(document)
        self.build_body(document, data)
        self._add_page_numbers(document)

        stream = io.BytesIO()
        document.save(stream)
        stream.seek(0)
        return stream

    @abstractmethod
    def build_body(self, doc: Document, data: TSchema) -> None:
        """
        Абстрактный метод генерации тела документа.
        Реализуется в каждом конкретном строителе.
        """
        raise NotImplementedError

    # ── Форматирование страниц ──────────────────────────────────────────────────

    def _apply_page_setup(self, doc: Document) -> None:
        """Применяет поля страницы по ГОСТ Р 7.0.97-2016"""
        for section in doc.sections:
            section.top_margin = self.MARGIN_TOP
            section.bottom_margin = self.MARGIN_BOTTOM
            section.left_margin = self.MARGIN_LEFT
            section.right_margin = self.MARGIN_RIGHT

    # ── Вспомогательные методы форматирования текста ───────────────────────────

    def _add_paragraph(
        self,
        doc: Document,
        text: str,
        bold: bool = False,
        align: WD_ALIGN_PARAGRAPH = WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_after: Pt = None,
        font_size: Pt = None,
        first_line_indent: bool = True,
    ):
        """Универсальный метод добавления форматированного абзаца"""
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = space_after or self.SPACE_AFTER_BODY
        p.paragraph_format.line_spacing = self.LINE_SPACING
        if first_line_indent:
            p.paragraph_format.first_line_indent = Inches(0.49)  # 1.25 см — абзацный отступ

        run = p.add_run(text)
        run.font.name = self.FONT_MAIN
        run.font.size = font_size or self.FONT_SIZE_BODY
        run.bold = bold
        return p

    def _add_section_title(self, doc: Document, text: str) -> None:
        """Добавляет заголовок раздела договора (жирный, без абзацного отступа)"""
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = self.SPACE_AFTER_SECTION
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = self.LINE_SPACING
        p.paragraph_format.first_line_indent = Pt(0)

        run = p.add_run(text)
        run.font.name = self.FONT_MAIN
        run.font.size = self.FONT_SIZE_BODY
        run.bold = True

    def _add_document_title(self, doc: Document, title: str) -> None:
        """Добавляет заголовок документа (центрирован, крупнее, жирный)"""
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.first_line_indent = Pt(0)

        run = p.add_run(title)
        run.font.name = self.FONT_MAIN
        run.font.size = self.FONT_SIZE_HEADER
        run.bold = True

    def _add_meta_line(self, doc: Document, city: str, date_str: str) -> None:
        """Добавляет строку «Город  [табуляция]  Дата» под заголовком"""
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(18)
        p.paragraph_format.first_line_indent = Pt(0)

        run_city = p.add_run(city)
        run_city.font.name = self.FONT_MAIN
        run_city.font.size = self.FONT_SIZE_BODY

        run_tab = p.add_run("\t" * 7)
        run_tab.font.name = self.FONT_MAIN

        run_date = p.add_run(f"{date_str} г.")
        run_date.font.name = self.FONT_MAIN
        run_date.font.size = self.FONT_SIZE_BODY

    def _add_preamble(
        self,
        doc: Document,
        party_one_name: str,
        party_one_signatory: str,
        party_one_basis: str,
        party_one_role: str,
        party_two_name: str,
        party_two_signatory: str,
        party_two_basis: str,
        party_two_role: str,
    ) -> None:
        """Генерирует стандартную юридическую преамбулу с определением сторон"""
        text = (
            f"{party_one_name}, в лице {party_one_signatory}, действующего на основании "
            f"{party_one_basis}, именуемый в дальнейшем «{party_one_role}», с одной стороны, и "
            f"{party_two_name}, в лице {party_two_signatory}, действующего на основании "
            f"{party_two_basis}, именуемый в дальнейшем «{party_two_role}», с другой стороны, "
            f"совместно именуемые «Стороны», заключили настоящий Договор о нижеследующем:"
        )
        self._add_paragraph(doc, text)

    def _add_signatures_table(
        self,
        doc: Document,
        party_one_role: str,
        party_two_role: str,
        party_one,
        party_two,
    ) -> None:
        """
        Генерирует двухколоночную таблицу реквизитов и подписей сторон.
        Стандартная для всех типов договоров.
        """
        self._add_section_title(doc, "АДРЕСА, РЕКВИЗИТЫ И ПОДПИСИ СТОРОН")

        table = doc.add_table(rows=1, cols=2)
        table.style = "Table Grid"

        # Заголовки колонок
        hdr = table.rows[0].cells
        self._set_cell_text(hdr[0], party_one_role.upper(), bold=True)
        self._set_cell_text(hdr[1], party_two_role.upper(), bold=True)

        # Реквизиты
        row = table.add_row().cells

        p1_text = (
            f"Наименование: {party_one.name}\n"
            f"ИНН: {party_one.inn}"
            + (f" / КПП: {party_one.kpp}" if party_one.kpp else "")
            + f"\nАдрес: {party_one.legal_address}\n"
            f"Р/с: {party_one.checking_account}\n"
            f"Банк: {party_one.bank_name}\n"
            f"БИК: {party_one.bik}\n\n"
            f"Подпись: _________________ ({party_one.signatory_name})"
        )
        p2_text = (
            f"Наименование: {party_two.name}\n"
            f"ИНН: {party_two.inn}"
            + (f" / КПП: {party_two.kpp}" if party_two.kpp else "")
            + f"\nАдрес: {party_two.legal_address}\n"
            f"Р/с: {party_two.checking_account}\n"
            f"Банк: {party_two.bank_name}\n"
            f"БИК: {party_two.bik}\n\n"
            f"Подпись: _________________ ({party_two.signatory_name})"
        )

        self._set_cell_text(row[0], p1_text)
        self._set_cell_text(row[1], p2_text)

    def _set_cell_text(self, cell, text: str, bold: bool = False) -> None:
        """Устанавливает форматированный текст в ячейке таблицы"""
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(text)
        run.font.name = self.FONT_MAIN
        run.font.size = self.FONT_SIZE_SMALL
        run.bold = bold

    def _add_page_numbers(self, doc: Document) -> None:
        """Добавляет нумерацию страниц в нижний колонтитул по центру"""
        section = doc.sections[0]
        footer = section.footer
        paragraph = footer.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

        run = paragraph.add_run()
        run.font.name = self.FONT_MAIN
        run.font.size = self.FONT_SIZE_SMALL

        # XML-вставка поля номера страницы
        fldChar_begin = OxmlElement("w:fldChar")
        fldChar_begin.set(qn("w:fldCharType"), "begin")

        instrText = OxmlElement("w:instrText")
        instrText.text = "PAGE"

        fldChar_end = OxmlElement("w:fldChar")
        fldChar_end.set(qn("w:fldCharType"), "end")

        run._r.append(fldChar_begin)
        run._r.append(instrText)
        run._r.append(fldChar_end)