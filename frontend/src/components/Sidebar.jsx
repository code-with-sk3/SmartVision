
import { NavLink } from 'react-router-dom'

function Sidebar() {
  const links = [
    { name: 'Dashboard', path: '/', icon: 'bi-speedometer2' },
    { name: 'Students', path: '/students', icon: 'bi-people' },
    { name: 'Attendance', path: '/attendance', icon: 'bi-calendar-check' },
    { name: 'Reports', path: '/reports', icon: 'bi-file-earmark-bar-graph' },
  ]

  return (
    <aside
      className="bg-dark text-white p-3"
      style={{
        width: '260px',
        minWidth: '260px',
      }}
    >
      <div className="mb-4 pb-3 border-bottom border-secondary">
        <h4 className="fw-bold mb-1">
          SmartVision
        </h4>

        <small className="text-secondary">
          Attendance Management
        </small>
      </div>

      <nav className="d-flex flex-column gap-2">
        {links.map((link) => (
          <NavLink
            key={link.path}
            to={link.path}
            end={link.path === '/'}
            className={({ isActive }) =>
              `text-decoration-none rounded p-3 ${
                isActive
                  ? 'bg-primary text-white'
                  : 'text-white-50'
              }`
            }
          >
            <span className="fw-medium">
              {link.name}
            </span>
          </NavLink>
        ))}
      </nav>

      <div className="mt-5 pt-3 border-top border-secondary">
        <small className="text-secondary">
          AI-Based Attendance System
        </small>
      </div>
    </aside>
  )
}

export default Sidebar
