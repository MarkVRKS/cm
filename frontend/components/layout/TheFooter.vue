<template>
  <!--
    components/layout/TheFooter.vue — ContentMafia · КОНТОРА
    Минималистичный «нотариальный» футер:
      · Золотой разделитель сверху
      · Логотип + tagline
      · Три колонки ссылок
      · Копирайт + юридическая оговорка
  -->
  <footer class="border-t border-line mt-auto">

    <!-- ─── Основной блок ─────────────────────────────────── -->
    <div class="section-inner py-16">

      <div class="grid grid-cols-1 md:grid-cols-4 gap-10">

        <!-- Колонка 1: Логотип + описание -->
        <div class="md:col-span-1 flex flex-col gap-4">
          <div class="flex items-center gap-2">
            <span class="block w-[2px] h-6 bg-gold" aria-hidden="true" />
            <span class="font-display text-[1.05rem] font-bold tracking-[0.08em] text-ink-primary">
              КОНТОРА
            </span>
          </div>
          <p class="font-serif italic text-sm text-ink-secondary leading-loose max-w-[220px]">
            Юридические документы по ГК&nbsp;РФ — для тех, кто понимает цену слова.
          </p>
          <p class="font-sc text-[0.65rem] tracking-eyebrow text-gold-dim uppercase">
            ContentMafia
          </p>
        </div>

        <!-- Колонка 2: Документы -->
        <div class="flex flex-col gap-3">
          <p class="font-sc text-eyebrow tracking-eyebrow text-gold-dim uppercase mb-1">
            Документы
          </p>
          <NuxtLink
            v-for="doc in footerDocLinks"
            :key="doc.href"
            :to="doc.href"
            class="font-sc text-[0.78rem] tracking-nav text-ink-secondary uppercase transition-colors duration-200 hover:text-gold"
          >
            {{ doc.label }}
          </NuxtLink>
        </div>

        <!-- Колонка 3: О нас -->
        <div class="flex flex-col gap-3">
          <p class="font-sc text-eyebrow tracking-eyebrow text-gold-dim uppercase mb-1">
            Famiglia
          </p>
          <NuxtLink
            v-for="link in footerAboutLinks"
            :key="link.href"
            :to="link.href"
            class="font-sc text-[0.78rem] tracking-nav text-ink-secondary uppercase transition-colors duration-200 hover:text-gold"
          >
            {{ link.label }}
          </NuxtLink>
        </div>

        <!-- Колонка 4: Контакт -->
        <div class="flex flex-col gap-3">
          <p class="font-sc text-eyebrow tracking-eyebrow text-gold-dim uppercase mb-1">
            Контакт
          </p>
          <a
            href="mailto:don@contentmafia.ru"
            class="font-sc text-[0.78rem] tracking-nav text-ink-secondary uppercase transition-colors duration-200 hover:text-gold"
          >
            don@contentmafia.ru
          </a>
          <a
            href="https://t.me/contentmafia"
            target="_blank"
            rel="noopener noreferrer"
            class="font-sc text-[0.78rem] tracking-nav text-ink-secondary uppercase transition-colors duration-200 hover:text-gold"
          >
            Telegram
          </a>
        </div>

      </div>

    </div>

    <!-- ─── Подвал: копирайт ─────────────────────────────── -->
    <div class="border-t border-line px-6 md:px-10 py-5 flex flex-col sm:flex-row items-center justify-between gap-3">

      <p class="font-sans text-[0.72rem] text-ink-muted">
        © {{ currentYear }} ContentMafia. Все документы соответствуют ГК&nbsp;РФ.
      </p>

      <p class="font-serif italic text-[0.72rem] text-ink-muted text-center sm:text-right">
        Omertà — кодекс молчания в силе.
      </p>

    </div>

  </footer>
</template>

<script setup lang="ts">
import { computed } from 'vue'

const currentYear = computed(() => new Date().getFullYear())

const footerDocLinks = [
  { href: '/generate/services', label: 'Договор услуг' },
  { href: '/generate/nda',      label: 'NDA' },
  { href: '/generate/offer',    label: 'Публичная оферта' },
  { href: '/generate/rent',     label: 'Договор аренды' },
  { href: '/generate/supply',   label: 'Договор поставки' },
] as const

const footerAboutLinks = [
  { href: '/#kodeks',  label: 'Кодекс чести' },
  { href: '/#karera',  label: 'Карьера' },
  { href: '/privacy',  label: 'Конфиденциальность' },
  { href: '/terms',    label: 'Условия использования' },
] as const
</script>