// ============================================================
//  nuxt.config.ts  —  ContentMafia · КОНТОРА frontend
//  Stack: Nuxt 3 · Tailwind CSS · Pinia · GSAP · Lenis
// ============================================================

// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  // ─── Compatibility & Dev ──────────────────────────────────
  compatibilityDate: '2024-11-01',
  devtools: { enabled: process.env.NODE_ENV === 'development' },

  // ─── Modules ─────────────────────────────────────────────
  modules: [
    '@nuxtjs/tailwindcss',   // npm i -D @nuxtjs/tailwindcss
    '@nuxtjs/google-fonts',  // npm i -D @nuxtjs/google-fonts
    '@pinia/nuxt',           // npm i @pinia/nuxt pinia
  ],

  // ─── Tailwind ─────────────────────────────────────────────
  tailwindcss: {
    configPath: '~/tailwind.config.ts',
    cssPath: '~/assets/css/main.css',
    // exposeConfig: true gives access to resolved Tailwind config in runtime
    exposeConfig: true,
  },

  // ─── Google Fonts ─────────────────────────────────────────
  // Fonts match kontora_v3.html source exactly
  googleFonts: {
    families: {
      // Display & headlines (hero titles, section headers, card numbers)
      'Playfair Display': {
        wght: [400, 600, 700, 900],
        ital: [400, 700],
      },
      // Body serif (section leads, italic subtitles, legal text)
      'Cormorant Garamond': {
        wght: [400, 500, 600],
        ital: [400],
      },
      // Small caps (eyebrows, nav links, labels, stat captions)
      'Cormorant SC': {
        wght: [400, 500, 600],
      },
      // Utility sans-serif (UI copy, form fields, descriptive text)
      Inter: {
        wght: [300, 400, 500, 600],
      },
    },
    display: 'swap',   // prevent FOUT
    preload: true,     // inject <link rel="preload"> for critical fonts
    download: false,   // keep hosted by Google CDN; set true to self-host
  },

  // ─── Pinia ───────────────────────────────────────────────
  pinia: {
    storesDirs: ['./stores/**'],
  },

  // ─── App head / HTML defaults ─────────────────────────────
  app: {
    head: {
      title: 'КОНТОРА — Генератор юридических документов',
      titleTemplate: '%s | ContentMafia',
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        {
          name: 'description',
          content:
            'ContentMafia КОНТОРА — сервис генерации юридических документов по ГК РФ. ' +
            'Договор услуг, NDA, публичная оферта, договор аренды и другие — за минуты.',
        },
        { property: 'og:title', content: 'КОНТОРА — ContentMafia' },
        { property: 'og:type', content: 'website' },
        { property: 'og:description', content: 'Юридические документы по ГК РФ — мгновенно.' },
        { name: 'theme-color', content: '#0A0705' },
      ],
      // NOTE: 'dark' class on <html> activates Tailwind dark: variant by default.
      // ThemeToggle.vue will toggle between '' and 'dark' at runtime.
      htmlAttrs: {
        lang: 'ru',
        class: 'dark',
      },
      link: [
        // Preconnect hints (the actual font links are injected by @nuxtjs/google-fonts)
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
      ],
    },

    // Smooth page transitions (pairs with CSS in main.css: .page-enter-active, etc.)
    pageTransition: { name: 'page', mode: 'out-in' },
    layoutTransition: { name: 'layout', mode: 'out-in' },
  },

  // ─── Global CSS ───────────────────────────────────────────
  // main.css holds: CSS variables, base resets, Tailwind @layer base/components,
  // and page/layout transition CSS.
  css: ['~/assets/css/main.css'],

  // ─── TypeScript ───────────────────────────────────────────
  typescript: {
    strict: true,
    typeCheck: false, // flip to true for build-time type checking (slower builds)
  },

  // ─── Runtime Config ───────────────────────────────────────
  runtimeConfig: {
    // Server-only: never exposed to the browser
    jwtSecretKey: process.env.JWT_SECRET_KEY || '',

    // Public: accessible via useRuntimeConfig() on client and server
    public: {
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://localhost:8000/api/v1',
      appName: 'ContentMafia КОНТОРА',
      appVersion: '2.0.0',
    },
  },

  // ─── Vite ─────────────────────────────────────────────────
  vite: {
    // Pre-bundle GSAP and Lenis so they don't re-process on every HMR
    optimizeDeps: {
      include: [
        'gsap',
        'gsap/ScrollTrigger',
        'gsap/TextPlugin',
        'lenis',            // npm i lenis
      ],
    },
  },

  // ─── Experimental ─────────────────────────────────────────
  experimental: {
    payloadExtraction: true,  // improved SSR payload size
  },
})