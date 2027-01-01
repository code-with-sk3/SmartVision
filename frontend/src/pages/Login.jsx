
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'

import { loginAdmin } from '../services/authService'

function Login() {
  const navigate = useNavigate()

  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [showPassword, setShowPassword] = useState(false)

  const handleLogin = async (e) => {
    e.preventDefault()

    try {
      setLoading(true)
      setError('')

      await loginAdmin({
        username: username.trim(),
        password,
      })

      navigate('/', { replace: true })
    } catch (err) {
      console.error('Login error:', err)

      setError(
        err.response?.data?.detail ||
        'Unable to login. Please check your backend connection.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div
      className="min-vh-100 d-flex justify-content-center align-items-center bg-light p-3"
    >
      <div
        className="card border-0 shadow p-4"
        style={{ width: '100%', maxWidth: '420px' }}
      >
        <div className="text-center mb-4">
          <div className="mb-3">
            <span
              className="badge bg-primary fs-5 p-3 rounded-circle"
            >
              SV
            </span>
          </div>

          <h2 className="fw-bold">SmartVision</h2>

          <p className="text-muted">
            Admin Login
          </p>
        </div>

        {error && (
          <div className="alert alert-danger">
            {error}
          </div>
        )}

        <form onSubmit={handleLogin}>
          <div className="mb-3">
            <label className="form-label">
              Username
            </label>

            <input
              type="text"
              className="form-control"
              placeholder="Enter admin username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
              autoComplete="username"
            />
          </div>

          <div className="mb-4">
            <label className="form-label">
              Password
            </label>

            <div className="input-group">
              <input
                type={showPassword ? 'text' : 'password'}
                className="form-control"
                placeholder="Enter admin password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                autoComplete="current-password"
              />

              <button
                type="button"
                className="btn btn-outline-secondary"
                onClick={() => setShowPassword(!showPassword)}
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>
          </div>

          <button
            type="submit"
            className="btn btn-primary w-100"
            disabled={loading}
          >
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <p className="text-center text-muted small mt-4 mb-0">
          Authorized administrator access only.
        </p>
      </div>
    </div>
  )
}

export default Login
