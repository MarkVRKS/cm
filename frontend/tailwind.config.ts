// ============================================================
//  tailwind.config.ts  —  ContentMafia · КОНТОРА design system
//  Extracted from kontora_v3.html + warroom-landing.html
// ============================================================

import type { Config } from 'tailwindcss'

// ─────────────────────────────────────────────────────────────
//  DESIGN TOKENS — raw hex values for reference and JS access
//  These also power the CSS variables defined in main.css.
// ─────────────────────────────────────────────────────────────
export const DARK = {
  bgBase:        '#0A0705',
  bgSurface:     '#141009',
  bgCard:        '#1E1610',
  bgCardHover:   '#261D12',
  gold:          '#C9A84C',
  goldDim:       '#8B6914',
  goldPale:      '#E8D48A',
  textPrimary:   '#F0E8D8',
  textSecondary: '#B8A888',
  textMuted:     '#705E48',
  textOnGold:    '#0A0705',
  error:         '#E07070',
  success:       '#7EB88A',
} as const

export const LIGHT = {
  bgBase:        '#F7F3EC',
  bgSurface:     '#EDE7DB',
  bgCard:        '#FFFFFF',
  bgCardHover:   '#FDF8F2',
  gold:          '#9A6F0A',
  goldDim:       '#C4920E',
  goldPale:      '#7A5508',
  textPrimary:   '#1A1208',
  textSecondary: '#5A4320',
  textMuted:     '#9A8060',
  textOnGold:    '#FFFFFF',
  error:         '#C0392B',
  success:       '#27AE60',
} as const

// ─────────────────────────────────────────────────────────────
//  IMPORTANT — how theming works in this project:
//
//  1. main.css defines :root (dark) and .dark (same) + :root.light
//     overrides for all --var tokens.
//  2. ThemeToggle.vue toggles `html.classList` between '' and 'dark'.
//  3. Tailwind colors below use CSS var() references so every
//     utility like `bg-surface` or `text-gold` automatically
//     respects the active theme without any `dark:` variants needed
//     for palette colors. Reserve `dark:` for structural/layout
//     differences only.
//
//  OPACITY MODIFIER NOTE:
//  var()-based colors don't support Tailwind opacity modifiers
//  like `bg-gold/30` out of the box. Use raw Tailwind opacity
//  utilities (opacity-30) on the element, or use `bg-gold-dim`
//  which is already the dimmed variant. Where CSS alpha is
//  needed, use Tailwind's `[bg:rgba(...)]` escape hatch or a
//  dedicated utility class in @layer components in main.css.
// ─────────────────────────────────────────────────────────────

const config: Config = {
  // ─── Dark mode strategy ──────────────────────────────────
  // 'class' → toggle by adding/removing .dark on <html>
  darkMode: 'class',

  // ─── Content paths (Nuxt 3 structure) ───────────────────
  content: [
    './components/**/*.{js,vue,ts}',
    './layouts/**/*.vue',
    './pages/**/*.vue',
    './plugins/**/*.{js,ts}',
    './composables/**/*.{js,ts}',
    './utils/**/*.{js,ts}',
    './app.vue',
    './error.vue',
  ],

  theme: {
    // ─── Override default screens for this project ─────────
    screens: {
      sm:  '480px',
      md:  '768px',
      lg:  '1024px',
      xl:  '1280px',
      '2xl': '1440px',
    },

    extend: {
      // ─── Colors ──────────────────────────────────────────
      // CSS-var-based palette: adapts to theme automatically
      colors: {
        bg: {
          base:         'var(--bg-base)',
          surface:      'var(--bg-surface)',
          card:         'var(--bg-card)',
          'card-hover': 'var(--bg-card-hover)',
        },

        // Gold accent scale
        gold: {
          DEFAULT: 'var(--gold)',
          dim:     'var(--gold-dim)',
          pale:    'var(--gold-pale)',
        },

        // Text palette
        ink: {
          primary:   'var(--text-primary)',
          secondary: 'var(--text-secondary)',
          muted:     'var(--text-muted)',
          'on-gold': 'var(--text-on-gold)',
        },

        // Border shades (semi-transparent gold)
        line: {
          DEFAULT: 'var(--border)',
          hover:   'var(--border-hover)',
        },

        // Semantic states
        state: {
          error:   'var(--error)',
          success: 'var(--success)',
        },

        // ── Static raw palette ──
        // Use these in JS (GSAP fromVars, inline styles, charts)
        // when you need a concrete hex regardless of theme.
        mafia: {
          // Dark palette
          'd-base':    DARK.bgBase,
          'd-surface': DARK.bgSurface,
          'd-card':    DARK.bgCard,
          'd-gold':    DARK.gold,
          'd-gold-dim':DARK.goldDim,
          'd-text':    DARK.textPrimary,
          // Light palette
          'l-base':    LIGHT.bgBase,
          'l-surface': LIGHT.bgSurface,
          'l-card':    LIGHT.bgCard,
          'l-gold':    LIGHT.gold,
          'l-gold-dim':LIGHT.goldDim,
          'l-text':    LIGHT.textPrimary,
        },
      },

      // ─── Font families ───────────────────────────────────
      fontFamily: {
        // Playfair Display → hero titles, section headers, card numbers, stats
        display: ['"Playfair Display"', '"Georgia"', 'serif'],
        // Cormorant Garamond → body serif, section leads, italic subtitles
        serif:   ['"Cormorant Garamond"', '"Georgia"', 'serif'],
        // Cormorant SC → eyebrows, nav links, form labels, card actions
        sc:      ['"Cormorant SC"', '"Georgia"', 'serif'],
        // Inter → UI copy, form fields, descriptive body text
        sans:    ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
      },

      // ─── Font sizes (matched to source) ─────────────────
      fontSize: {
        'eyebrow':       ['0.72rem',  { letterSpacing: '0.38em', lineHeight: '1' }],
        'nav-link':      ['0.82rem',  { letterSpacing: '0.15em', lineHeight: '1' }],
        'card-law':      ['0.68rem',  { letterSpacing: '0.14em', lineHeight: '1' }],
        'card-action':   ['0.74rem',  { letterSpacing: '0.20em', lineHeight: '1' }],
        'stat-label':    ['0.72rem',  { letterSpacing: '0.20em', lineHeight: '1' }],
        'btn':           ['0.85rem',  { letterSpacing: '0.20em', lineHeight: '1' }],
        'section-lead':  ['1.20rem',  { lineHeight: '1.75' }],
        'stat-num':      ['2.40rem',  { lineHeight: '1' }],
        'card-num':      ['2.80rem',  { lineHeight: '1' }],
        // Fluid/clamp sizes (use as CSS custom values via [] escape if needed)
        'section-title': ['clamp(2rem,4vw,3.2rem)', { lineHeight: '1.15' }],
        'hero-display':  ['clamp(3.2rem,8vw,6.5rem)', { lineHeight: '1' }],
      },

      // ─── Border radius ───────────────────────────────────
      // This project uses sharp corners throughout — "premium legal" aesthetic.
      // Zero radius is Tailwind default; explicit override ensures no rounding.
      borderRadius: {
        none: '0px',
        sm:   '2px',   // only for micro-details like checklist-item
        DEFAULT: '0px',
      },

      // ─── Box shadows ─────────────────────────────────────
      boxShadow: {
        // Card hover lift  (from .doc-card:hover in source)
        'card':      '0 20px 55px rgba(0,0,0,0.22), 0 0 35px rgba(201,168,76,0.09)',
        // Primary CTA hover  (from .btn-primary:hover)
        'btn-gold':  '0 8px 28px rgba(201,168,76,0.28)',
        // Magnetic button hover  (from premium-cursor.css)
        'btn-mag':   '0 10px 40px rgba(139,0,0,0.3)',
        // Scroll progress bar glow
        'progress':  '0 0 8px rgba(201,168,76,0.6)',
        // Nav bar on scroll
        'nav':       '0 4px 28px rgba(0,0,0,0.35)',
      },

      // ─── Backdrop blur ───────────────────────────────────
      backdropBlur: {
        nav: '16px', // used by TheNavbar.vue backdrop-filter
      },

      // ─── Max width ───────────────────────────────────────
      maxWidth: {
        content: '1200px',   // .section-inner max-width from source
        form:    '700px',    // .calc-box and wide form panels
        faq:     '760px',    // .faq-list
        prose:   '580px',    // hero desc, form intro text
      },

      // ─── Spacing extras ──────────────────────────────────
      spacing: {
        nav: '68px',   // nav height — use pt-nav on page content
        18: '4.5rem',
        22: '5.5rem',
        26: '6.5rem',
      },

      // ─── Z-index ─────────────────────────────────────────
      zIndex: {
        nav:    '200',
        progress: '201',
        cursor: '10000',
        toast:  '9000',
      },

      // ─── Transition duration ─────────────────────────────
      transitionDuration: {
        DEFAULT: '350',
        fast:    '250',
        slow:    '500',
      },

      // ─── Animation (source keyframes recreated) ──────────
      animation: {
        // Hero entrance (staggered via animation-delay in components)
        'fade-up':       'fadeUp 0.9s ease forwards',
        // Rotating wax seal in hero
        'seal-rotate':   'sealRotate 35s linear infinite',
        // Gold pulse rings behind hero
        'pulse-ring':    'pulsering 4s ease-in-out infinite',
        'pulse-ring-2':  'pulsering 4s ease-in-out 1.3s infinite',
        'pulse-ring-3':  'pulsering 4s ease-in-out 2.6s infinite',
        // Typewriter cursor blink
        'blink-caret':   'blinkCaret 0.75s step-end infinite',
      },

      keyframes: {
        // Used for hero section enter animations (stagger via delay)
        fadeUp: {
          from: { opacity: '0', transform: 'translateY(22px)' },
          to:   { opacity: '1', transform: 'translateY(0)' },
        },
        // Hero seal rotating ornament
        sealRotate: {
          to: { transform: 'rotate(360deg)' },
        },
        // Gold pulsing rings in hero background
        pulsering: {
          '0%':   { opacity: '0',    transform: 'translate(-50%,-50%) scale(0.3)' },
          '40%':  { opacity: '0.12' },
          '100%': { opacity: '0',    transform: 'translate(-50%,-50%) scale(1.1)' },
        },
        // Typewriter blinking cursor
        blinkCaret: {
          '0%,100%': { borderColor: 'var(--gold)' },
          '50%':     { borderColor: 'transparent' },
        },
      },

      // ─── Line height ─────────────────────────────────────
      lineHeight: {
        tight:  '1.15',
        base:   '1.70',
        loose:  '1.75',
        legal:  '1.62',  // card descriptions
      },

      // ─── Letter spacing ──────────────────────────────────
      letterSpacing: {
        eyebrow:  '0.38em',
        wide:     '0.22em',
        wider:    '0.20em',
        widest:   '0.42em',
        nav:      '0.15em',
        label:    '0.18em',
      },
    },
  },

  plugins: [
    // Add @tailwindcss/typography if you render markdown legal content:
    // require('@tailwindcss/typography'),
  ],
}

export default config