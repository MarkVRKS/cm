<template>
  <!--
    pages/kontora/index.vue — ContentMafia · КОНТОРА
    Главная страница генератора юридических документов.

    Секции:
    · Hero       — typewriter GSAP TextPlugin + магнитные кнопки + pulse rings
    · Stats      — анимированные счётчики при скролле (ScrollTrigger)
    · Services   — карточки с glow-эффектом через mousemove
    · CTA        — финальный призыв к действию

    Анимации:
    · GSAP TextPlugin — typewriter (стирание/печать слов в hero)
    · GSAP ScrollTrigger — fade-up для секций и счётчики
    · Магнитные кнопки — GSAP + mousemove смещение
    · Glow-карточки — CSS-переменные --mouse-x / --mouse-y + mousemove
    · Кастомный курсор — красная точка (premium-cursor.css логика)
  -->

  <!-- Кастомный курсор: красная точка -->
  <div ref="cursorDotRef" class="custom-cursor-dot" aria-hidden="true" />

  <div class="relative overflow-hidden">

    <!-- ════════════════════════════════════════════════
         ORNAMENTAL BACKGROUND
         Дамаск-паттерн + виньетка — ДНК бренда
    ═══════════════════════════════════════════════════ -->
    <div
      ref="ornamentalBgRef"
      class="ornamental-bg"
      aria-hidden="true"
    >
      <div class="damask-pattern" />
      <div class="vignette" />
    </div>

    <!-- ════════════════════════════════════════════════
         HERO SECTION
    ═══════════════════════════════════════════════════ -->
    <section
      id="hero"
      class="
        relative min-h-screen flex items-center justify-center
        px-6 pt-nav pb-20
        overflow-hidden
      "
    >
      <!-- Pulse rings (золотые концентрические круги) -->
      <div class="absolute inset-0 flex items-center justify-center pointer-events-none" aria-hidden="true">
        <div class="animate-pulse-ring" />
        <div class="animate-pulse-ring-2" />
        <div class="animate-pulse-ring-3" />
      </div>

      <div class="relative z-10 max-w-content mx-auto text-center">

        <!-- Eyebrow badge -->
        <div
          ref="heroBadgeRef"
          class="
            inline-flex items-center gap-3
            font-sc text-eyebrow tracking-eyebrow uppercase
            text-gold mb-8
            opacity-0
          "
        >
          <span class="text-gold-dim">◆</span>
          <span>Est. 2026 · Генератор документов</span>
          <span class="text-gold-dim">◆</span>
        </div>

        <!-- Hero title с typewriter -->
        <h1
          ref="heroTitleRef"
          class="
            font-display
            text-hero-display font-black
            text-ink-primary
            leading-tight uppercase tracking-tight
            mb-6
            opacity-0
          "
        >
          <span class="block">КОНТОРА</span>
          <span class="block text-gold">
            <!-- Статический префикс -->
            <span ref="typewriterPrefixRef">Создаём </span>
            <!-- Меняющийся текст через GSAP TextPlugin -->
            <span
              ref="typewriterWordRef"
              class="
                border-r-2 border-gold
                pr-1
                animate-blink-caret
              "
            >Договоры</span>
          </span>
        </h1>

        <!-- Hero subtitle -->
        <p
          ref="heroSubtitleRef"
          class="
            font-serif text-section-lead
            text-ink-secondary
            max-w-prose mx-auto
            mb-10
            leading-loose
            opacity-0
          "
        >
          Юридические документы по ГК РФ — за минуты.<br/>
          Профессиональные шаблоны, адаптированные к вашей ситуации.
        </p>

        <!-- Hero CTA — магнитные кнопки -->
        <div
          ref="heroActionsRef"
          class="flex flex-wrap items-center justify-center gap-4 opacity-0"
        >
          <button
            ref="btnPrimaryRef"
            class="btn--primary btn-magnetic"
            @click="scrollToServices"
          >
            <span class="btn-magnetic__inner font-sc text-btn tracking-wider px-8 py-4 block">
              Создать документ
            </span>
          </button>

          <button
            ref="btnOutlineRef"
            class="btn--outline btn-magnetic"
            @click="scrollToServices"
          >
            <span class="btn-magnetic__inner font-sc text-btn tracking-wider px-8 py-4 block">
              Все шаблоны
            </span>
          </button>
        </div>

        <!-- Hero quote -->
        <div
          ref="heroQuoteRef"
          class="
            mt-16
            font-serif italic
            text-ink-muted text-sm
            opacity-0
          "
        >
          <span class="text-gold text-2xl leading-none align-middle mr-1">"</span>
          Закон — что дышло. Мы знаем, куда его повернуть.
          <span class="text-gold text-2xl leading-none align-middle ml-1">"</span>
        </div>

      </div>

      <!-- Scroll indicator -->
      <div
        class="
          absolute bottom-8 left-1/2 -translate-x-1/2
          flex flex-col items-center gap-2
          text-ink-muted
        "
        aria-hidden="true"
      >
        <span class="font-sc text-[0.65rem] tracking-[0.3em] uppercase">Прокрутите</span>
        <div class="w-px h-10 bg-gradient-to-b from-gold to-transparent animate-fade-up" />
      </div>
    </section>

    <!-- ════════════════════════════════════════════════
         STATS SECTION
    ═══════════════════════════════════════════════════ -->
    <section
      id="stats"
      ref="statsSectionRef"
      class="
        relative py-20
        border-t border-b border-line
        bg-bg-surface
      "
    >
      <div class="max-w-content mx-auto px-6">
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-8">
          <div
            v-for="(stat, i) in stats"
            :key="stat.label"
            :ref="el => { if (el) statRefs[i] = el as HTMLElement }"
            class="text-center opacity-0 translate-y-5"
          >
            <!-- Число -->
            <div class="font-display text-stat-num font-black text-gold leading-none mb-2">
              <span :ref="el => { if (el) statCounterRefs[i] = el as HTMLElement }">0</span>
              <span class="text-gold-dim">{{ stat.suffix }}</span>
            </div>
            <!-- Лейбл -->
            <p class="font-sc text-stat-label tracking-wider uppercase text-ink-secondary">
              {{ stat.label }}
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- ════════════════════════════════════════════════
         SERVICES SECTION — glow-карточки
    ═══════════════════════════════════════════════════ -->
    <section
      id="services"
      ref="servicesSectionRef"
      class="relative py-24 px-6"
    >
      <div class="max-w-content mx-auto">

        <!-- Section header -->
        <div
          ref="servicesHeaderRef"
          class="text-center mb-16 opacity-0"
        >
          <p class="font-sc text-eyebrow tracking-eyebrow uppercase text-gold mb-4">
            ◆ Наши услуги ◆
          </p>
          <h2 class="font-display text-section-title font-black text-ink-primary uppercase mb-4">
            Документальный арсенал
          </h2>
          <div class="w-20 h-px bg-gold mx-auto" />
        </div>

        <!-- Service cards grid -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div
            v-for="(service, i) in services"
            :key="service.slug"
            :ref="el => { if (el) serviceCardRefs[i] = el as HTMLElement }"
            class="
              service-card
              relative
              bg-bg-card
              border border-line
              p-8
              cursor-pointer
              group
              opacity-0
              overflow-hidden
            "
            @mousemove="handleCardGlow($event, i)"
            @mouseleave="clearCardGlow(i)"
            @click="navigateToService(service.slug)"
          >
            <!-- Glow layer -->
            <div class="card-glow-layer" />

            <!-- Card number -->
            <div class="font-display text-card-num font-black text-gold-dim leading-none mb-4 opacity-40">
              {{ String(i + 1).padStart(2, '0') }}
            </div>

            <!-- Icon -->
            <div class="text-3xl mb-4">{{ service.icon }}</div>

            <!-- Title -->
            <h3 class="
              font-display text-xl font-bold
              text-ink-primary uppercase tracking-wide
              mb-3
              group-hover:text-gold
              transition-colors duration-fast
            ">
              {{ service.title }}
            </h3>

            <!-- Law reference -->
            <p class="
              font-sc text-card-law tracking-wide uppercase
              text-gold-dim mb-3
            ">
              {{ service.lawRef }}
            </p>

            <!-- Description -->
            <p class="
              font-sans text-sm text-ink-secondary
              leading-legal mb-6
            ">
              {{ service.description }}
            </p>

            <!-- Action -->
            <div class="
              flex items-center gap-2
              font-sc text-card-action tracking-wider uppercase
              text-gold
              group-hover:gap-3
              transition-all duration-fast
            ">
              <span>Создать</span>
              <span class="text-gold-dim">→</span>
            </div>

            <!-- Gold border on hover (bottom accent) -->
            <div class="
              absolute bottom-0 left-0 right-0
              h-px
              bg-gradient-to-r from-transparent via-gold to-transparent
              opacity-0
              group-hover:opacity-100
              transition-opacity duration-fast
            " />
          </div>
        </div>

      </div>
    </section>

    <!-- ════════════════════════════════════════════════
         CTA SECTION
    ═══════════════════════════════════════════════════ -->
    <section
      ref="ctaSectionRef"
      class="
        relative py-24 px-6
        border-t border-line
        bg-bg-surface
        overflow-hidden
      "
    >
      <!-- Декоративный элемент фона -->
      <div
        class="
          absolute inset-0 flex items-center justify-center
          pointer-events-none select-none
          text-[20rem] font-display font-black
          text-gold opacity-[0.015]
          leading-none
        "
        aria-hidden="true"
      >⚜</div>

      <div
        ref="ctaContentRef"
        class="relative z-10 max-w-prose mx-auto text-center opacity-0"
      >
        <p class="font-sc text-eyebrow tracking-eyebrow uppercase text-gold mb-6">
          ◆ Готовы начать ◆
        </p>
        <h2 class="font-display text-section-title font-black text-ink-primary uppercase mb-6 leading-tight">
          Первый документ — бесплатно
        </h2>
        <p class="font-serif text-section-lead text-ink-secondary leading-loose mb-10">
          Зарегистрируйтесь и создайте свой первый юридический документ прямо сейчас.
          Без подписки, без скрытых платежей.
        </p>

        <div class="flex flex-wrap items-center justify-center gap-4">
          <NuxtLink
            to="/auth/register"
            class="btn--primary btn-magnetic"
          >
            <span class="btn-magnetic__inner font-sc text-btn tracking-wider px-10 py-4 block">
              Войти в Контору
            </span>
          </NuxtLink>
          <NuxtLink
            to="#services"
            class="btn--outline btn-magnetic"
          >
            <span class="btn-magnetic__inner font-sc text-btn tracking-wider px-10 py-4 block">
              Посмотреть шаблоны
            </span>
          </NuxtLink>
        </div>
      </div>
    </section>

  </div>
</template>

<script setup lang="ts">
/**
 * pages/kontora/index.vue — ContentMafia · КОНТОРА
 * Полный клиент-side скрипт с:
 *  · GSAP TextPlugin typewriter (Hero)
 *  · GSAP ScrollTrigger fade-up (секции, карточки)
 *  · GSAP ScrollTrigger counter animation (Stats)
 *  · Магнитные кнопки (GSAP + mousemove)
 *  · Glow-карточки (CSS-переменные + mousemove)
 *  · Кастомный курсор (красная точка)
 */

import { ref, onMounted, onBeforeUnmount } from 'vue'
import { useRouter } from 'vue-router'

// ─── Meta ────────────────────────────────────────────────────
useHead({
  title: 'КОНТОРА — Генератор юридических документов',
  meta: [
    {
      name: 'description',
      content:
        'ContentMafia КОНТОРА — создавайте профессиональные юридические документы ' +
        'по ГК РФ за минуты. Договоры, NDA, оферты и многое другое.',
    },
  ],
})

const router = useRouter()

// ─── Refs: DOM ───────────────────────────────────────────────
const cursorDotRef      = ref<HTMLElement | null>(null)
const ornamentalBgRef   = ref<HTMLElement | null>(null)
const heroBadgeRef      = ref<HTMLElement | null>(null)
const heroTitleRef      = ref<HTMLElement | null>(null)
const typewriterWordRef = ref<HTMLElement | null>(null)
const heroSubtitleRef   = ref<HTMLElement | null>(null)
const heroActionsRef    = ref<HTMLElement | null>(null)
const heroQuoteRef      = ref<HTMLElement | null>(null)
const btnPrimaryRef     = ref<HTMLElement | null>(null)
const btnOutlineRef     = ref<HTMLElement | null>(null)
const statsSectionRef   = ref<HTMLElement | null>(null)
const servicesSectionRef = ref<HTMLElement | null>(null)
const servicesHeaderRef = ref<HTMLElement | null>(null)
const ctaSectionRef     = ref<HTMLElement | null>(null)
const ctaContentRef     = ref<HTMLElement | null>(null)

// Динамические массивы refs
const statRefs         = ref<HTMLElement[]>([])
const statCounterRefs  = ref<HTMLElement[]>([])
const serviceCardRefs  = ref<HTMLElement[]>([])

// ─── Data: Stats ─────────────────────────────────────────────
const stats = [
  { value: 47,   suffix: '+',  label: 'Шаблонов'       },
  { value: 1200, suffix: '+',  label: 'Документов'      },
  { value: 15,   suffix: ' ₽', label: 'за документ'    },
  { value: 99,   suffix: '%',  label: 'точность ГК РФ' },
] as const

// ─── Data: Services ──────────────────────────────────────────
const services = [
  {
    slug:        'dogovor-uslug',
    icon:        '⚖️',
    title:       'Договор услуг',
    lawRef:      'ГК РФ Гл. 39',
    description: 'Возмездное оказание услуг. Акт, штрафные санкции, защита исполнителя и заказчика.',
  },
  {
    slug:        'nda',
    icon:        '🔒',
    title:       'NDA / Соглашение о конфиденциальности',
    lawRef:      'ГК РФ ст. 857',
    description: 'Защита коммерческой тайны, ноу-хау и персональных данных. Двусторонний и односторонний формат.',
  },
  {
    slug:        'oferta',
    icon:        '📜',
    title:       'Публичная оферта',
    lawRef:      'ГК РФ ст. 437',
    description: 'Для SaaS, маркетплейсов и онлайн-сервисов. Акцепт, тарифы, порядок расчётов.',
  },
  {
    slug:        'arenda',
    icon:        '🏢',
    title:       'Договор аренды',
    lawRef:      'ГК РФ Гл. 34',
    description: 'Аренда помещений, оборудования, транспорта. Акт приёма-передачи, депозит, ответственность.',
  },
  {
    slug:        'podryad',
    icon:        '🔨',
    title:       'Договор подряда',
    lawRef:      'ГК РФ Гл. 37',
    description: 'Строительный и бытовой подряд. Смета, сроки, гарантия, устранение недостатков.',
  },
  {
    slug:        'agentskiy',
    icon:        '🤝',
    title:       'Агентский договор',
    lawRef:      'ГК РФ Гл. 52',
    description: 'Представительство интересов, партнёрские программы, реферальные схемы.',
  },
]

// ─── Navigation ──────────────────────────────────────────────
function navigateToService(slug: string): void {
  router.push(`/kontora/${slug}`)
}

function scrollToServices(): void {
  const el = document.getElementById('services')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}

// ─── Card Glow Effect ─────────────────────────────────────────
/**
 * Обновляет CSS-переменные --mouse-x / --mouse-y у карточки.
 * Glow-слой (.card-glow-layer) использует их через radial-gradient.
 */
function handleCardGlow(e: MouseEvent, index: number): void {
  const card = serviceCardRefs.value[index]
  if (!card) return

  const rect = card.getBoundingClientRect()
  const x = ((e.clientX - rect.left) / rect.width)  * 100
  const y = ((e.clientY - rect.top)  / rect.height) * 100

  card.style.setProperty('--mouse-x', `${x}%`)
  card.style.setProperty('--mouse-y', `${y}%`)
  card.style.setProperty('--glow-opacity', '1')
}

function clearCardGlow(index: number): void {
  const card = serviceCardRefs.value[index]
  if (!card) return
  card.style.setProperty('--glow-opacity', '0')
}

// ─── Custom Cursor ────────────────────────────────────────────
let cursorRafId: number | null = null
let cursorX = 0
let cursorY = 0
let cursorTargetX = 0
let cursorTargetY = 0

function initCustomCursor(): void {
  const dot = cursorDotRef.value
  if (!dot) return

  // Моментальная позиция
  const onMouseMove = (e: MouseEvent): void => {
    cursorTargetX = e.clientX
    cursorTargetY = e.clientY
  }

  document.addEventListener('mousemove', onMouseMove)

  // RAF-цикл для плавного следования
  const tick = (): void => {
    cursorX += (cursorTargetX - cursorX) * 0.2
    cursorY += (cursorTargetY - cursorY) * 0.2
    dot.style.left = `${cursorX}px`
    dot.style.top  = `${cursorY}px`
    cursorRafId = requestAnimationFrame(tick)
  }

  cursorRafId = requestAnimationFrame(tick)

  // Cleanup reference
  ;(dot as any)._cleanup = (): void => {
    document.removeEventListener('mousemove', onMouseMove)
  }
}

// ─── GSAP Animations ──────────────────────────────────────────
let gsapCtx: { revert: () => void } | null = null

async function initAnimations(): Promise<void> {
  // Dynamic imports — клиент only, не попадают в SSR bundle
  const { gsap }         = await import('gsap')
  const { TextPlugin }   = await import('gsap/TextPlugin')
  const { ScrollTrigger } = await import('gsap/ScrollTrigger')

  // Регистрируем плагины
  gsap.registerPlugin(TextPlugin, ScrollTrigger)

  // Создаём GSAP-контекст для clean-up при unmount
  gsapCtx = gsap.context(() => {

    // ── 1. Hero entrance (staggered fade-up) ──────────────────
    const heroTl = gsap.timeline({ defaults: { ease: 'power3.out' } })

    heroTl
      .to(heroBadgeRef.value, {
        opacity: 1,
        y: 0,
        duration: 0.7,
        delay: 0.2,
      })
      .to(heroTitleRef.value, {
        opacity: 1,
        y: 0,
        duration: 0.9,
      }, '-=0.4')
      .to(heroSubtitleRef.value, {
        opacity: 1,
        y: 0,
        duration: 0.8,
      }, '-=0.5')
      .to(heroActionsRef.value, {
        opacity: 1,
        y: 0,
        duration: 0.7,
      }, '-=0.4')
      .to(heroQuoteRef.value, {
        opacity: 1,
        y: 0,
        duration: 0.6,
      }, '-=0.3')

    // ── 2. Typewriter — TextPlugin ─────────────────────────────
    const words = [
      'Договоры',
      'NDA',
      'Оферты',
      'Акты',
      'Подряд',
      'Документы',
    ]

    let wordIndex = 0

    const typeNext = (): void => {
      const word = words[wordIndex % words.length]
      wordIndex++

      gsap.timeline()
        // Стираем текущее слово
        .to(typewriterWordRef.value, {
          duration:   word.length * 0.05 + 0.2,
          text:       { value: '', delimiter: '' },
          ease:       'none',
        })
        // Пауза (курсор мигает на пустом поле)
        .to({}, { duration: 0.3 })
        // Печатаем новое слово
        .to(typewriterWordRef.value, {
          duration:   word.length * 0.07,
          text:       { value: word, delimiter: '' },
          ease:       'none',
          onComplete: (): void => {
            // Пауза перед следующей итерацией
            gsap.delayedCall(2.0, typeNext)
          },
        })
    }

    // Стартуем typewriter после hero-entrance
    gsap.delayedCall(2.0, typeNext)

    // ── 3. Parallax орнаментального фона ─────────────────────
    if (ornamentalBgRef.value) {
      gsap.to(ornamentalBgRef.value, {
        yPercent: 30,
        ease: 'none',
        scrollTrigger: {
          trigger: 'body',
          start:   'top top',
          end:     'bottom bottom',
          scrub:   true,
        },
      })
    }

    // ── 4. Stats section — fade-up + counters ─────────────────
    statRefs.value.forEach((el, i) => {
      gsap.to(el, {
        opacity:  1,
        y:        0,
        duration: 0.6,
        delay:    i * 0.12,
        ease:     'power2.out',
        scrollTrigger: {
          trigger:  statsSectionRef.value,
          start:    'top 80%',
          once:     true,
        },
      })
    })

    // Counter animation (число от 0 до target)
    statCounterRefs.value.forEach((el, i) => {
      const target = stats[i].value
      const obj    = { val: 0 }

      gsap.to(obj, {
        val:      target,
        duration: 1.8,
        ease:     'power2.out',
        scrollTrigger: {
          trigger:  statsSectionRef.value,
          start:    'top 80%',
          once:     true,
        },
        onUpdate(): void {
          // Для больших чисел — с разделителем тысяч
          el.textContent = Math.round(obj.val).toLocaleString('ru-RU')
        },
      })
    })

    // ── 5. Services header + cards ─────────────────────────────
    gsap.to(servicesHeaderRef.value, {
      opacity:  1,
      y:        0,
      duration: 0.8,
      ease:     'power2.out',
      scrollTrigger: {
        trigger:  servicesSectionRef.value,
        start:    'top 80%',
        once:     true,
      },
    })

    serviceCardRefs.value.forEach((el, i) => {
      gsap.to(el, {
        opacity:  1,
        y:        0,
        duration: 0.7,
        delay:    i * 0.08,
        ease:     'power2.out',
        scrollTrigger: {
          trigger:  servicesSectionRef.value,
          start:    'top 70%',
          once:     true,
        },
      })
    })

    // ── 6. CTA section ─────────────────────────────────────────
    gsap.to(ctaContentRef.value, {
      opacity:  1,
      y:        0,
      duration: 0.9,
      ease:     'power2.out',
      scrollTrigger: {
        trigger:  ctaSectionRef.value,
        start:    'top 80%',
        once:     true,
      },
    })

    // ── 7. Magnetic buttons ─────────────────────────────────────
    const magneticButtons = document.querySelectorAll<HTMLElement>('.btn-magnetic')

    magneticButtons.forEach((btn) => {
      const strength = 0.35 // Сила магнетизма (0..1)

      const onMove = (e: MouseEvent): void => {
        const rect   = btn.getBoundingClientRect()
        const cx     = rect.left + rect.width  / 2
        const cy     = rect.top  + rect.height / 2
        const dx     = (e.clientX - cx) * strength
        const dy     = (e.clientY - cy) * strength

        gsap.to(btn, {
          x:        dx,
          y:        dy,
          duration: 0.5,
          ease:     'power3.out',
        })
      }

      const onLeave = (): void => {
        gsap.to(btn, {
          x:        0,
          y:        0,
          duration: 0.6,
          ease:     'elastic.out(1.1, 0.5)',
        })
      }

      btn.addEventListener('mousemove',  onMove)
      btn.addEventListener('mouseleave', onLeave)

      // Сохраняем для cleanup
      ;(btn as any)._magCleanup = (): void => {
        btn.removeEventListener('mousemove',  onMove)
        btn.removeEventListener('mouseleave', onLeave)
      }
    })

  }) // end gsap.context
}

// ─── Lifecycle ────────────────────────────────────────────────
onMounted(async () => {
  // Кастомный курсор
  initCustomCursor()

  // Инициализируем GSAP-анимации асинхронно
  await initAnimations()
})

onBeforeUnmount(() => {
  // GSAP cleanup
  if (gsapCtx) {
    gsapCtx.revert()
    gsapCtx = null
  }

  // Cursor cleanup
  if (cursorRafId !== null) {
    cancelAnimationFrame(cursorRafId)
    cursorRafId = null
  }
  const dot = cursorDotRef.value
  if (dot && (dot as any)._cleanup) {
    (dot as any)._cleanup()
  }

  // Magnetic buttons cleanup
  document.querySelectorAll<HTMLElement>('.btn-magnetic').forEach((btn) => {
    if ((btn as any)._magCleanup) {
      (btn as any)._magCleanup()
    }
  })
})
</script>

<style scoped>
/*
  ──────────────────────────────────────────────────────────────
  Scoped стили для pages/kontora/index.vue

  Здесь только то, что невозможно выразить через Tailwind:
  · .card-glow-layer — radial-gradient с CSS-переменными
  · .btn-magnetic — overflow hidden для inner span
  · Начальные translate для fade-up (до GSAP)
  ──────────────────────────────────────────────────────────────
*/

/* ── Card Glow Layer ─────────────────────────────────────────── */
.card-glow-layer {
  position:       absolute;
  inset:          0;
  pointer-events: none;
  opacity:        var(--glow-opacity, 0);
  transition:     opacity 0.3s ease;
  background:     radial-gradient(
    600px circle at var(--mouse-x, 50%) var(--mouse-y, 50%),
    rgba(201, 168, 76, 0.08) 0%,
    transparent 60%
  );
  z-index: 0;
}

/* Убедимся что контент карточки над glow-слоем */
.service-card > *:not(.card-glow-layer) {
  position: relative;
  z-index:  1;
}

/* ── Magnetic button wrapper ─────────────────────────────────── */
.btn-magnetic {
  /* Не устанавливаем overflow:hidden здесь — внутри btn--primary/outline
     уже есть нужные стили. Это просто якорная точка для GSAP. */
  display:     inline-block;
  user-select: none;
}

/* ── Hero initial state (до GSAP animate) ────────────────────── */
/* translate-y-5 = translateY(1.25rem) — стартовая позиция для fade-up */
/* opacity-0 уже задан через Tailwind-класс в template             */

/* ── Stats initial translate ─────────────────────────────────── */
[ref="statRefs"] {
  transform: translateY(1.25rem);
}

/* ── Scroll-indicator animation ─────────────────────────────── */
@keyframes fadeInDown {
  from { opacity: 0; transform: scaleY(0); transform-origin: top; }
  to   { opacity: 1; transform: scaleY(1); transform-origin: top; }
}

/* ── Service card border on hover ───────────────────────────── */
.service-card {
  transition: border-color 0.3s ease, box-shadow 0.3s ease, transform 0.3s ease;
}

.service-card:hover {
  border-color: var(--border-hover);
  box-shadow:   var(--shadow-card);
  transform:    translateY(-3px);
}
</style>