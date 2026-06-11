<template>
  <!--
    app.vue — ContentMafia · КОНТОРА
    Root entry point.
    · Wraps <NuxtPage /> in <NuxtLayout> for persistent layout support.
    · Provides a minimal SSR-safe <html> shell (lang & dark class are
      set in nuxt.config.ts → app.head.htmlAttrs; we don't duplicate here).
    · Lenis is initialised client-side only (onMounted) to avoid SSR hydration
      mismatches. The instance is provided globally via app.provide so any
      composable / component can inject and pause/resume it.
  -->
  <NuxtLayout>
    <NuxtPage />
  </NuxtLayout>
</template>

<script setup lang="ts">
import { onMounted, onBeforeUnmount, provide } from 'vue'

// ─── Lenis type (imported lazily on client only) ───────────
// We use a ref-like variable declared in module scope so that
// onBeforeUnmount can reach it for cleanup.
let lenisInstance: InstanceType<typeof import('lenis').default> | null = null

// ─── Provide key: any child can inject('lenis') ──────────
provide('lenis', () => lenisInstance)

// ─── Client-only Lenis initialisation ────────────────────
// onMounted runs exclusively in the browser, guaranteeing that
// `window` and `document` are available and that Lenis never
// executes during SSR — which would crash the Node.js server.
onMounted(async () => {
  // Dynamic import keeps Lenis out of the SSR bundle entirely.
  const { default: Lenis } = await import('lenis')

  lenisInstance = new Lenis({
    // Smoothing factor: higher = smoother but more laggy.
    // 0.1 is the sweet spot for a premium "cinematic" feel.
    lerp: 0.1,

    // Duration of the momentum deceleration curve (seconds).
    // Works alongside lerp; set to 0 when using lerp.
    // Kept at 0 to rely purely on lerp-based smoothing.
    duration: 0,

    // Use CSS transform: translate3d for scroll — avoids layout
    // recalculations and keeps painting on the compositor thread.
    // "translate" is the modern Lenis v2 equivalent of `wrapper`.
    // orientation: 'vertical' is the default; explicit for clarity.
    orientation: 'vertical',

    // Smooth wheel scrolling enabled
    smoothWheel: true,

    // Don't smooth touch/trackpad inertia — native iOS/Android feel
    // is already smooth; double-smoothing feels sluggish on mobile.
    touchMultiplier: 1.5,

    // Respect `data-lenis-prevent` on inner scrollable containers
    // (e.g. the document preview textarea in the generator form).
    prevent: (node: Element) => node.hasAttribute('data-lenis-prevent'),
  })

  // ─── RAF loop ───────────────────────────────────────────
  // Lenis requires being ticked every animation frame.
  // We wire it into the browser's requestAnimationFrame loop.
  function raf(time: number) {
    lenisInstance?.raf(time)
    rafId = requestAnimationFrame(raf)
  }

  let rafId = requestAnimationFrame(raf)

  // ─── Cleanup: store rafId for unmount cancellation ──────
  // We attach it to the instance for easy access below.
  ;(lenisInstance as any)._rafId = rafId
})

// ─── Destroy Lenis on app teardown ───────────────────────
// Prevents memory leaks when the app hot-reloads in dev mode
// or when the component is unmounted in tests.
onBeforeUnmount(() => {
  if (lenisInstance) {
    const rafId = (lenisInstance as any)._rafId
    if (typeof rafId === 'number') {
      cancelAnimationFrame(rafId)
    }
    lenisInstance.destroy()
    lenisInstance = null
  }
})
</script>