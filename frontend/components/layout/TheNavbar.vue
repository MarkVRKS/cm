<template>
  <!--
    components/layout/TheNavbar.vue — ContentMafia · КОНТОРА
    Фиксированный навбар с:
      · Логотипом (wordmark с золотым акцентом)
      · Навигационными ссылками на разделы
      · Переключателем темы (dark ↔ light)
      · CTA-кнопкой «Войти в Контору»

    Стили:
      · Стекло: backdrop-blur + полупрозрачный фон (--nav-bg)
      · Нижний бордер: 1px gold (opacity меняется при скролле)
      · GSAP-less: чистый CSS-transition для смягчения появления бордера
  -->
  <header
    :class="[
      'fixed top-0 left-0 right-0 z-nav',
      'flex items-center justify-between',
      'px-6 md:px-10 h-[68px]',
      'transition-all duration-500',
      // Стекло + бордер появляются при скролле
      isScrolled
        ? 'border-b border-line backdrop-blur-nav'
        : 'border-b border-transparent',
    ]"
    style="background: var(--nav-bg);"
  >

    <!-- ─── Логотип ─────────────────────────────────────── -->
    <NuxtLink
      to="/"
      class="flex items-center gap-3 group select-none"
      aria-label="ContentMafia — на главную"
    >
      <!-- Вертикальная золотая черта — «дверной косяк» конторы -->
      <span
        class="block w-[2px] h-7 bg-gold transition-opacity duration-300 group-hover:opacity-60"
        aria-hidden="true"
      />

      <span class="flex flex-col leading-none">
        <!-- Надсловие — «подпись нотариуса» -->
        <span
          class="font-sc text-[0.55rem] tracking-[0.42em] text-gold-dim uppercase"
        >
          La Famiglia
        </span>
        <!-- Основное слово -->
        <span
          class="font-display text-[1.15rem] font-bold tracking-[0.08em] text-ink-primary"
        >
          КОНТОРА
        </span>
      </span>
    </NuxtLink>

    <!-- ─── Центральная навигация (скрыта на mobile) ─────── -->
    <nav
      class="hidden lg:flex items-center gap-8"
      aria-label="Основная навигация"
    >
      <NuxtLink
        v-for="link in navLinks"
        :key="link.href"
        :to="link.href"
        class="nav-link group relative font-sc text-nav-link tracking-nav text-ink-secondary uppercase transition-colors duration-300 hover:text-gold"
        active-class="text-gold"
      >
        {{ link.label }}
        <!-- Подчёркивание-акцент при hover / active -->
        <span
          class="absolute -bottom-0.5 left-0 h-px w-0 bg-gold transition-all duration-300 group-hover:w-full"
          aria-hidden="true"
        />
      </NuxtLink>
    </nav>

    <!-- ─── Правая группа: тема + CTA ───────────────────── -->
    <div class="flex items-center gap-4">

      <!-- ── Переключатель темы ─────────────────────────── -->
      <button
        type="button"
        :aria-label="isDark ? 'Переключить на светлую тему' : 'Переключить на тёмную тему'"
        :title="isDark ? 'Светлая тема' : 'Тёмная тема'"
        class="
          relative flex items-center justify-center
          w-9 h-9
          border border-line
          text-ink-secondary
          transition-all duration-300
          hover:border-gold hover:text-gold
          focus-visible:outline-gold
        "
        @click="toggleTheme"
      >
        <!-- Иконка Солнца (светлая тема активна) -->
        <Transition name="theme-icon" mode="out-in">
          <SunIcon
            v-if="isDark"
            :size="16"
            stroke-width="1.5"
            aria-hidden="true"
          />
          <MoonIcon
            v-else
            :size="16"
            stroke-width="1.5"
            aria-hidden="true"
          />
        </Transition>
      </button>

      <!-- ── CTA «Войти в Контору» ──────────────────────── -->
      <NuxtLink
        to="/auth/login"
        class="
          hidden sm:inline-flex items-center gap-2
          btn--primary
          text-btn tracking-wider
          px-5 py-2.5
          transition-all duration-300
        "
      >
        <LogInIcon :size="14" stroke-width="1.5" aria-hidden="true" />
        <span>Войти в Контору</span>
      </NuxtLink>

      <!-- ── Бургер (только mobile) ──────────────────────── -->
      <button
        type="button"
        class="
          flex lg:hidden items-center justify-center
          w-9 h-9
          border border-line
          text-ink-secondary
          transition-all duration-300
          hover:border-gold hover:text-gold
        "
        :aria-label="isMobileMenuOpen ? 'Закрыть меню' : 'Открыть меню'"
        :aria-expanded="isMobileMenuOpen"
        @click="isMobileMenuOpen = !isMobileMenuOpen"
      >
        <Transition name="theme-icon" mode="out-in">
          <XIcon v-if="isMobileMenuOpen" :size="18" stroke-width="1.5" aria-hidden="true" />
          <MenuIcon v-else :size="18" stroke-width="1.5" aria-hidden="true" />
        </Transition>
      </button>

    </div>

  </header>

  <!-- ─── Mobile menu (drawer) ──────────────────────────────── -->
  <!--
    Появляется под навбаром, закрывается при клике по ссылке или
    при скролле. position: fixed, чтобы не сдвигать layout.
  -->
  <Transition name="mobile-menu">
    <div
      v-if="isMobileMenuOpen"
      class="
        fixed top-[68px] left-0 right-0 z-[199]
        border-b border-line
        lg:hidden
      "
      style="background: var(--nav-bg); backdrop-filter: blur(16px);"
    >
      <nav
        class="flex flex-col px-6 py-4 gap-1"
        aria-label="Мобильная навигация"
      >
        <NuxtLink
          v-for="link in navLinks"
          :key="`m-${link.href}`"
          :to="link.href"
          class="
            flex items-center gap-3
            font-sc text-[0.8rem] tracking-[0.18em] uppercase
            text-ink-secondary
            py-3 border-b border-line last:border-0
            transition-colors duration-200
            hover:text-gold
          "
          active-class="text-gold"
          @click="isMobileMenuOpen = false"
        >
          <component
            :is="link.icon"
            :size="14"
            stroke-width="1.5"
            aria-hidden="true"
          />
          {{ link.label }}
        </NuxtLink>

        <!-- CTA в mobile drawer -->
        <NuxtLink
          to="/auth/login"
          class="btn--primary text-btn tracking-wider px-5 py-3 mt-3 text-center"
          @click="isMobileMenuOpen = false"
        >
          Войти в Контору
        </NuxtLink>

      </nav>
    </div>
  </Transition>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import {
  SunIcon,
  MoonIcon,
  LogInIcon,
  MenuIcon,
  XIcon,
  ScaleIcon,
  BookOpenIcon,
  BriefcaseIcon,
} from 'lucide-vue-next'

// ─── Навигационные ссылки ────────────────────────────────────
// Используем иконки из lucide-vue-next; label строго в Cormorant SC
const navLinks = [
  { href: '/#kontora',   label: 'Контора',        icon: ScaleIcon      },
  { href: '/#kodeks',    label: 'Кодекс чести',   icon: BookOpenIcon   },
  { href: '/#karera',    label: 'Карьера',         icon: BriefcaseIcon  },
] as const

// ─── Скролл-состояние ────────────────────────────────────────
// При прокрутке > 10px навбар получает glassmorphism-фон и бордер

const isScrolled = ref(false)
let scrollHandler: (() => void) | null = null

// ─── Mobile menu ─────────────────────────────────────────────
const isMobileMenuOpen = ref(false)

// ─── Тема ────────────────────────────────────────────────────
// Источник правды — класс на document.documentElement.
// По умолчанию nuxt.config.ts ставит class="dark" на <html>.

const isDark = ref(true)

/**
 * Переключает тему:
 *   · добавляет / убирает класс 'dark' у <html>
 *   · добавляет класс 'light' (для CSS-переменных из main.css)
 *   · сохраняет выбор в localStorage (SSR-safe: только в onMounted)
 */
function toggleTheme(): void {
  const html = document.documentElement
  if (isDark.value) {
    html.classList.remove('dark')
    html.classList.add('light')
    isDark.value = false
    localStorage.setItem('cm-theme', 'light')
  } else {
    html.classList.remove('light')
    html.classList.add('dark')
    isDark.value = true
    localStorage.setItem('cm-theme', 'dark')
  }
}

// ─── Lifecycle ───────────────────────────────────────────────

onMounted(() => {
  // Восстановить тему из localStorage
  const saved = localStorage.getItem('cm-theme')
  const html = document.documentElement

  if (saved === 'light') {
    html.classList.remove('dark')
    html.classList.add('light')
    isDark.value = false
  } else {
    // Дефолт: dark (уже задан в nuxt.config.ts, но синхронизируем ref)
    html.classList.remove('light')
    html.classList.add('dark')
    isDark.value = true
  }

  // Scroll listener для glassmorphism
  scrollHandler = () => {
    isScrolled.value = window.scrollY > 10
  }
  window.addEventListener('scroll', scrollHandler, { passive: true })
  // Инициализация
  scrollHandler()
})

onBeforeUnmount(() => {
  if (scrollHandler) {
    window.removeEventListener('scroll', scrollHandler)
    scrollHandler = null
  }
  isMobileMenuOpen.value = false
})
</script>

<style scoped>
/*
  Transition для иконки темы и бургера.
  mode="out-in" уже задан в <Transition>, здесь только CSS.
*/
.theme-icon-enter-active,
.theme-icon-leave-active {
  transition: opacity 0.15s ease, transform 0.15s ease;
}

.theme-icon-enter-from {
  opacity: 0;
  transform: rotate(-45deg) scale(0.7);
}

.theme-icon-leave-to {
  opacity: 0;
  transform: rotate(45deg) scale(0.7);
}

/* Mobile menu slide-down */
.mobile-menu-enter-active {
  transition: opacity 0.25s ease, transform 0.25s ease;
}

.mobile-menu-leave-active {
  transition: opacity 0.2s ease, transform 0.2s ease;
}

.mobile-menu-enter-from,
.mobile-menu-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}
</style>