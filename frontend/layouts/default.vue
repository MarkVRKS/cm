<template>
  <!--
    layouts/default.vue — ContentMafia · КОНТОРА
    Основная обёртка всех страниц.
    Структура: TheNavbar → <slot /> (контент страницы) → TheFooter
    ScrollProgress монтируется здесь, чтобы работал глобально.
  -->
  <div class="min-h-screen flex flex-col bg-bg-base text-ink-primary">

    <!-- ─── Scroll progress bar ──────────────────────────── -->
    <!-- Тонкая золотая полоска под навбаром (из main.css: #scroll-progress) -->
    <div
      id="scroll-progress"
      aria-hidden="true"
    />

    <!-- ─── Navigation ──────────────────────────────────── -->
    <TheNavbar />

    <!-- ─── Page content ────────────────────────────────── -->
    <!--
      pt-nav = padding-top: 68px (переменная из tailwind.config.ts → spacing.nav)
      Компенсирует фиксированный навбар, чтобы контент не уезжал под него.
    -->
    <main class="flex-1 pt-nav">
      <slot />
    </main>

    <!-- ─── Footer ──────────────────────────────────────── -->
    <TheFooter />

  </div>
</template>

<script setup lang="ts">
import { onMounted, onBeforeUnmount } from 'vue'

// ─── Scroll Progress Bar ─────────────────────────────────────
// Обновляем ширину #scroll-progress пропорционально прокрутке страницы.
// Логика клиент-only: guard через onMounted.

let scrollHandler: (() => void) | null = null

onMounted(() => {
  const progressEl = document.getElementById('scroll-progress')
  if (!progressEl) return

  scrollHandler = () => {
    const scrollTop = window.scrollY
    const docHeight = document.documentElement.scrollHeight - window.innerHeight

    if (docHeight <= 0) {
      progressEl.style.width = '0%'
      return
    }

    const pct = Math.min((scrollTop / docHeight) * 100, 100)
    progressEl.style.width = `${pct}%`
  }

  window.addEventListener('scroll', scrollHandler, { passive: true })
  // Инициализация при маунте (если страница уже проскроллена)
  scrollHandler()
})

onBeforeUnmount(() => {
  if (scrollHandler) {
    window.removeEventListener('scroll', scrollHandler)
    scrollHandler = null
  }
})
</script>