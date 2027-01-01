
import { BrowserRouter, Routes, Route, Outlet } from 'react-router-dom'

import Sidebar from './components/Sidebar'
import Topbar from './components/Topbar'
import ProtectedRoute from './components/ProtectedRoute'

import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import Students from './pages/Students'
import Attendance from './pages/Attendance'
import Reports from './pages/Reports'
import NotFound from './pages/NotFound'

function MainLayout() {
  return (
    <div className="d-flex flex-column flex-lg-row min-vh-100">
      <Sidebar />

      <div className="flex-grow-1" style={{ minWidth: 0 }}>
        <Topbar />

        <main className="p-3 p-md-4 bg-light min-vh-100">
          <Outlet />
        </main>
      </div>
    </div>
  )
}

function App() {
  return (
    <BrowserRouter>
      <Routes>

        {/* Public login page */}
        <Route path="/login" element={<Login />} />

        {/* Protected application */}
        <Route element={<ProtectedRoute />}>
          <Route element={<MainLayout />}>
            <Route path="/" element={<Dashboard />} />
            <Route path="/students" element={<Students />} />
            <Route path="/attendance" element={<Attendance />} />
            <Route path="/reports" element={<Reports />} />
            <Route path="*" element={<NotFound />} />
          </Route>
        </Route>

      </Routes>
    </BrowserRouter>
  )
}

export default App
