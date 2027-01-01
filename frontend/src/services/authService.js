
import api from './api'

export const loginAdmin = async (credentials) => {
  const response = await api.post('/auth/login', credentials)

  const { access_token, username } = response.data

  localStorage.setItem('smartvision_token', access_token)
  localStorage.setItem('smartvision_admin', username)

  return response.data
}

export const logoutAdmin = () => {
  localStorage.removeItem('smartvision_token')
  localStorage.removeItem('smartvision_admin')
}

export const isAuthenticated = () => {
  return Boolean(localStorage.getItem('smartvision_token'))
}

export const getAdminUsername = () => {
  return localStorage.getItem('smartvision_admin') || 'Admin'
}
