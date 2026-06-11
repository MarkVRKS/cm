"""
Пакет `services` — сервисный слой бизнес-логики платформы ContentMafia.

Содержит:
- `contract_service` — оркестрация генерации договоров (Application Layer);
- `document_builders` — конкретные строители .docx по паттерну Strategy
  (Infrastructure Layer), регистрируемые в `ContractFactory`.
"""