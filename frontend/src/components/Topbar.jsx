
import { useNavigate } from 'react-router-dom'

import {
  logoutAdmin,
  getAdminUsername,
} from '../services/authService'

function Topbar() {
  const navigate = useNavigate()

  const handleLogout = () => {
    logoutAdmin()
    navigate('/login', { replace: true })
  }

  return (
    <header className="bg-white border-bottom px-3 px-md-4 py-3">
      <div className="d-flex justify-content-between align-items-center gap-2">
        <div>
          <h5 className="mb-0 fw-bold">
            Admin Dashboard
          </h5>

          <small className="text-muted">
            Welcome, {getAdminUsername()}
          </small>
        </div>

        <button
          className="btn btn-outline-danger btn-sm"
          onClick={handleLogout}
        >
          Logout
        </button>
      </div>
    </header>
  )
}

export default Topbar
