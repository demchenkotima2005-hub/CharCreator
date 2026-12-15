export default defineNuxtConfig({
  app: { head: { title: 'CharCraft' } },
  compatibilityDate: '2024-04-03',
  devtools: { enabled: true },
  buildDir: process.env.CHARCREATOR_BUILD_DIR || '.nuxt',
  ignore: ['**/.nuxt-marina/**'],
  runtimeConfig: {
    public: {
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://127.0.0.1:8002',
    },
  },
})
