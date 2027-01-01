
import { useCallback, useEffect, useState } from 'react'
import StatCard from '../components/StatCard'

import {
  getStudents,
  getAttendance,
  getTodayAttendance,
} from '../services/studentService'

function Dashboard() {
  const [stats, setStats] = useState({
    totalStudents: 0,
    presentToday: 0,
    absentToday: 0,
    totalRecords: 0,
  })

  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const fetchDashboardData = useCallback(async () => {
    try {
      setLoading(true)
      setError('')

      const [studentData, allAttendanceData, todayData] =
        await Promise.all([
          getStudents(1, 1),
          getAttendance(),
          getTodayAttendance(),
        ])

      const students = Array.isArray(studentData)
        ? studentData
        : studentData?.students || []

      const allRecords = Array.isArray(allAttendanceData)
        ? allAttendanceData
        : allAttendanceData?.attendance ||
          allAttendanceData?.records ||
          []

      const todayRecords = Array.isArray(todayData)
        ? todayData
        : todayData?.attendance ||
          todayData?.records ||
          []

      // Use backend's total count, not the fetched page length.
      const totalStudents = Number(
        studentData?.total_students ??
        studentData?.total ??
        studentData?.total_records ??
        students.length
      )

      // Count each student only once.
      const presentToday = new Set(
        todayRecords
          .filter((record) => record.status === 'Present')
          .map((record) => record.student_id)
          .filter(Boolean)
      ).size

      const absentToday = Math.max(
        0,
        totalStudents - presentToday
      )

      const totalRecords = Number(
        allAttendanceData?.total_records ??
        allRecords.length
      )

      setStats({
        totalStudents,
        presentToday,
        absentToday,
        totalRecords,
      })
    } catch (err) {
      console.error('Dashboard loading error:', err)

      setError(
        err.response?.data?.detail ||
        'Unable to load dashboard statistics. Please check your backend connection.'
      )
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchDashboardData()
  }, [fetchDashboardData])

  return (
    <div className="container-fluid px-0">

      {/* Dashboard heading */}
      <div className="d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3 mb-4">
        <div>
          <h2 className="fw-bold mb-1">
            Dashboard Overview
          </h2>

          <p className="text-muted mb-0">
            Monitor your student attendance system.
          </p>
        </div>

        <button
          className="btn btn-outline-primary"
          onClick={fetchDashboardData}
          disabled={loading}
        >
          {loading ? 'Refreshing...' : 'Refresh Dashboard'}
        </button>
      </div>

      {/* Loading state */}
      {loading && (
        <div className="card border-0 shadow-sm p-4 text-center">
          <div
            className="spinner-border text-primary mx-auto mb-3"
            role="status"
          >
            <span className="visually-hidden">
              Loading...
            </span>
          </div>

          <p className="text-muted mb-0">
            Loading dashboard statistics...
          </p>
        </div>
      )}

      {/* Error state */}
      {!loading && error && (
        <div className="alert alert-danger d-flex flex-column flex-sm-row justify-content-between align-items-sm-center gap-3">
          <span>{error}</span>

          <button
            className="btn btn-outline-danger"
            onClick={fetchDashboardData}
          >
            Try Again
          </button>
        </div>
      )}

      {/* Statistics */}
      {!loading && !error && (
        <>
          <div className="row g-3">
            <StatCard
              title="Total Students"
              value={stats.totalStudents}
              color="primary"
            />

            <StatCard
              title="Present Today"
              value={stats.presentToday}
              color="success"
            />

            <StatCard
              title="Absent Today"
              value={stats.absentToday}
              color="danger"
            />

            <StatCard
              title="Total Attendance Records"
              value={stats.totalRecords}
              color="info"
            />
          </div>

          {/* Empty state */}
          {stats.totalStudents === 0 && (
            <div className="card border-0 shadow-sm mt-4 p-4 text-center">
              <h5>No Students Registered</h5>

              <p className="text-muted mb-0">
                Register students to start using SmartVision.
              </p>
            </div>
          )}

          {stats.totalStudents > 0 &&
            stats.totalRecords === 0 && (
              <div className="alert alert-info mt-4 mb-0">
                No attendance records are available yet.
                Start the attendance system to record attendance.
              </div>
            )}

          <p className="text-muted small mt-4 mb-0">
            Attendance statistics are based on records currently
            stored in the database. Absent count is calculated as
            registered students minus students marked present today.
          </p>
        </>
      )}
    </div>
  )
}

export default Dashboard
