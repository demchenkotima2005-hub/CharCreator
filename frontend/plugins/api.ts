export default defineNuxtPlugin(() => {
  const config = useRuntimeConfig()
  const token = useAuthToken()
  const api = $fetch.create({
    baseURL: config.public.apiBase,
    onRequest({ options }) {
      if (token.value) {
        const headers = new Headers(options.headers as HeadersInit | undefined)
        headers.set('Authorization', `Bearer ${token.value}`)
        options.headers = headers
      }
    },
  })
  return { provide: { api } }
})
