// ============================================================
//  stores/kontora.ts — ContentMafia · КОНТОРА
//  Pinia store: мастер генерации юридических документов
//  Покрывает: состояние шагов, данные формы, API-вызов,
//  скачивание файла через Content-Disposition header.
// ============================================================

import { defineStore } from 'pinia'
import { ref, reactive } from 'vue'

// ─── Типы ────────────────────────────────────────────────────

/**
 * Тип договора — совпадает с маршрутами FastAPI:
 * POST /api/v1/kontora/generate/{type}
 */
export type ContractType =
  | 'services'      // Договор возмездного оказания услуг
  | 'nda'           // Соглашение о неразглашении
  | 'offer'         // Публичная оферта
  | 'rent'          // Договор аренды
  | 'employment'    // Трудовой договор
  | 'supply'        // Договор поставки

/**
 * Объект данных формы — произвольная карта полей.
 * Значения — строки, числа или null (до заполнения).
 * Вложенные объекты для двух сторон договора хранятся
 * по ключам party_one / party_two.
 */
export type ContractData = Record<string, unknown>

/**
 * Информация об ошибке генерации
 */
export interface KontoraError {
  code: string
  detail: string
}

// ─── Store ───────────────────────────────────────────────────

export const useKontoraStore = defineStore('kontora', () => {

  // ── Состояние ─────────────────────────────────────────────

  /** Текущий шаг мастера (0-based).
   *  Шаг 0 — выбор типа договора
   *  Шаг 1 — данные первой стороны
   *  Шаг 2 — данные второй стороны
   *  Шаг 3 — условия договора
   *  Шаг 4 — превью и подтверждение
   */
  const currentStep = ref<number>(0)

  /** Суммарное количество шагов мастера */
  const totalSteps = ref<number>(5)

  /** Тип выбранного договора */
  const contractType = ref<ContractType | null>(null)

  /**
   * Все данные формы.
   * Используем reactive-объект для реактивной вложенности.
   * Путь задаётся в нотации 'party_one.name', 'meta.city' и т.д.
   */
  const contractData = reactive<ContractData>({})

  /** true — идёт запрос к бэкенду */
  const isGenerating = ref<boolean>(false)

  /** Последняя ошибка генерации (null если успешно) */
  const lastError = ref<KontoraError | null>(null)

  /** Имя последнего сгенерированного файла */
  const lastFileName = ref<string | null>(null)

  // ── Навигация по шагам ────────────────────────────────────

  /** Переход к следующему шагу */
  function nextStep(): void {
    if (currentStep.value < totalSteps.value - 1) {
      currentStep.value++
    }
  }

  /** Переход к предыдущему шагу */
  function prevStep(): void {
    if (currentStep.value > 0) {
      currentStep.value--
    }
  }

  /** Переход к конкретному шагу */
  function goToStep(step: number): void {
    if (step >= 0 && step < totalSteps.value) {
      currentStep.value = step
    }
  }

  // ── Работа с данными формы ────────────────────────────────

  /**
   * Обновляет поле в contractData по dot-notation пути.
   *
   * Примеры:
   *   updateField('meta.city', 'Москва')
   *   updateField('party_one.name', 'ООО «Рога и Копыта»')
   *   updateField('conditions.amount', 150000)
   *
   * @param path   Путь вида 'parent.child.grandchild'
   * @param value  Любое значение
   */
  function updateField(path: string, value: unknown): void {
    const keys = path.split('.')
    let cursor: Record<string, unknown> = contractData

    for (let i = 0; i < keys.length - 1; i++) {
      const key = keys[i]
      if (!(key in cursor) || typeof cursor[key] !== 'object' || cursor[key] === null) {
        cursor[key] = {}
      }
      cursor = cursor[key] as Record<string, unknown>
    }

    cursor[keys[keys.length - 1]] = value
  }

  /** Устанавливает тип договора и сбрасывает данные формы */
  function setContractType(type: ContractType): void {
    contractType.value = type
    resetContractData()
  }

  /** Полный сброс данных формы (но не типа и не шага) */
  function resetContractData(): void {
    for (const key of Object.keys(contractData)) {
      delete contractData[key]
    }
  }

  /** Полный сброс мастера к начальному состоянию */
  function resetWizard(): void {
    currentStep.value = 0
    contractType.value = null
    lastError.value = null
    lastFileName.value = null
    isGenerating.value = false
    resetContractData()
  }

  // ── API: генерация и скачивание ───────────────────────────

  /**
   * Отправляет POST-запрос на бэкенд и инициирует скачивание .docx.
   *
   * Endpoint: POST /api/v1/kontora/generate/{type}
   * Body:     JSON с данными contractData
   * Response: binary stream (application/vnd.openxmlformats-officedocument...)
   * Header:   Content-Disposition: attachment; filename="..."
   *
   * Логика скачивания:
   *   1. Получаем binary response через fetch (responseType: blob).
   *   2. Извлекаем имя файла из Content-Disposition; fallback → 'contract.docx'.
   *   3. Создаём object URL, кликаем по <a>, немедленно revoke.
   */
  async function submitContract(): Promise<boolean> {
    if (!contractType.value) {
      lastError.value = {
        code: 'no_type',
        detail: 'Тип договора не выбран. Вернитесь к первому шагу.',
      }
      return false
    }

    isGenerating.value = true
    lastError.value = null
    lastFileName.value = null

    try {
      const config = useRuntimeConfig()
      const apiBase = config.public.apiBase as string
      const url = `${apiBase}/kontora/generate/${contractType.value}`

      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document, application/json',
        },
        credentials: 'include', // отправляем JWT-cookie, если есть
        body: JSON.stringify(contractData),
      })

      // ── Обработка ошибок HTTP ────────────────────────────
      if (!response.ok) {
        let errorDetail = `HTTP ${response.status}`

        try {
          const json = await response.json()
          errorDetail = json.detail ?? json.error ?? errorDetail
        } catch {
          // тело не JSON — оставляем HTTP-код
        }

        lastError.value = {
          code: `http_${response.status}`,
          detail: errorDetail,
        }
        return false
      }

      // ── Извлекаем имя файла из Content-Disposition ───────
      const disposition = response.headers.get('Content-Disposition') ?? ''
      let fileName = 'contract.docx'

      // Парсим: attachment; filename="договор_услуг_2025.docx"
      // или RFC 5987: filename*=UTF-8''%D0%B4%D0%BE%D0%B3...
      const utf8Match = disposition.match(/filename\*=UTF-8''([^;]+)/i)
      const asciiMatch = disposition.match(/filename="?([^";\n]+)"?/i)

      if (utf8Match?.[1]) {
        fileName = decodeURIComponent(utf8Match[1].trim())
      } else if (asciiMatch?.[1]) {
        fileName = asciiMatch[1].trim()
      }

      lastFileName.value = fileName

      // ── Blob → object URL → авто-клик ────────────────────
      const blob = await response.blob()
      const objectUrl = URL.createObjectURL(blob)

      const anchor = document.createElement('a')
      anchor.href = objectUrl
      anchor.download = fileName
      anchor.style.display = 'none'

      document.body.appendChild(anchor)
      anchor.click()
      document.body.removeChild(anchor)

      // Освобождаем память; 100ms даём браузеру начать скачивание
      setTimeout(() => URL.revokeObjectURL(objectUrl), 100)

      return true

    } catch (err: unknown) {
      const message = err instanceof Error
        ? err.message
        : 'Неизвестная ошибка сети'

      lastError.value = {
        code: 'network_error',
        detail: message,
      }
      return false

    } finally {
      isGenerating.value = false
    }
  }

  // ── Публичный интерфейс ───────────────────────────────────

  return {
    // state
    currentStep,
    totalSteps,
    contractType,
    contractData,
    isGenerating,
    lastError,
    lastFileName,

    // navigation
    nextStep,
    prevStep,
    goToStep,

    // data
    updateField,
    setContractType,
    resetContractData,
    resetWizard,

    // api
    submitContract,
  }
})