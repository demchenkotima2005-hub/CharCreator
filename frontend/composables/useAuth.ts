type ApiUser = { id: number; email: string; username: string }
type AuthResponse = { access_token: string; token_type: string; user: ApiUser }

export function useAuthToken() {
  return useCookie<string | null>('cc_access_token', { sameSite: 'lax', maxAge: 60 * 60 * 24 * 7 })
}

export function useAuth() {
  const token = useAuthToken()
  const user = useState<ApiUser | null>('cc_user', () => null)
  const { $api } = useNuxtApp()

  async function login(email: string, password: string) {
    const result = await $api<AuthResponse>('/auth/login', { method: 'POST', body: { email, password } })
    token.value = result.access_token
    user.value = result.user
    return result.user
  }
  async function register(email: string, username: string, password: string) {
    const result = await $api<AuthResponse>('/auth/register', { method: 'POST', body: { email, username, password } })
    token.value = result.access_token
    user.value = result.user
    return result.user
  }
  async function loadMe() {
    if (!token.value) return null
    try {
      user.value = await $api<ApiUser>('/auth/me')
      return user.value
    } catch (error: any) {
      if (error?.status !== 401 && error?.status !== 403) throw error
      clearSession()
      return null
    }
  }
  async function updateProfile(email: string, username: string, password: string) {
    user.value = await $api<ApiUser>('/auth/me', {
      method: 'PATCH', body: { email, username, current_password: password }
    })
  }
  function changePassword(currentPassword: string, newPassword: string) {
    return $api('/auth/me/password', {
      method: 'PATCH', body: { current_password: currentPassword, new_password: newPassword }
    })
  }
  async function deleteAccount(password: string) {
    await $api('/auth/me', { method: 'DELETE', body: { current_password: password } })
    await logout()
  }
  function clearSession() {
    token.value = null
    user.value = null
  }
  function logout() {
    clearSession()
    return navigateTo('/login')
  }
  return { token, user, login, register, loadMe, updateProfile, changePassword, deleteAccount, logout }
}
