export default defineNuxtRouteMiddleware((to) => {
  if (!useAuthToken().value) {
    return navigateTo({ path: '/login', query: to.path === '/library' ? { next: 'library' } : {} })
  }
})
