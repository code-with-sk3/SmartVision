
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000',
  headers: {
    'Content-Type': 'application/json',
  },
})

// Attach JWT token to every API request
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('smartvision_token')

    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }

    return config
  },
  (error) => Promise.reject(error)
)

// Handle expired or invalid tokens
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const requestUrl = error.config?.url || ''

    if (
      error.response?.status === 401 &&
      !requestUrl.includes('/auth/login')
    ) {
      localStorage.removeItem('smartvision_token')
      localStorage.removeItem('smartvision_admin')

      if (window.location.pathname !== '/login') {
        window.location.assign('/login')
      }
    }

    return Promise.reject(error)
  }
)

export default api
