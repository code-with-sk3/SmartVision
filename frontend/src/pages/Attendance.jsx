
import { useEffect, useState } from 'react'

import AttendanceTable from '../components/AttendanceTable'

import {
  getAttendance,
  getTodayAttendance,
  getAttendanceByDate,
} from '../services/studentService'

function Attendance() {
  const [records, setRecords] = useState([])

  const [filter, setFilter] = useState('today')
  const [selectedDate, setSelectedDate] = useState('')

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  // Fetch attendance according to selected filter
  const fetchAttendance = async () => {
    try {
      setLoading(true)
      setError('')

      let data

      if (filter === 'today') {
        data = await getTodayAttendance()
      } else if (filter === 'all') {
        data = await getAttendance()
      } else {
        if (!selectedDate) {
          setRecords([])
          return
        }

        data = await getAttendanceByDate(selectedDate)
      }

      // Backend may return an array or an object
      const attendanceRecords = Array.isArray(data)
        ? data
        : data.attendance || data.records || []

      setRecords(attendanceRecords)
    } catch (err) {
      console.error('Error fetching attendance:', err)

      setError(
        err.response?.data?.detail ||
        'Unable to load attendance records.'
      )

      setRecords([])
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchAttendance()
  }, [filter, selectedDate])

  return (
    <div className="container-fluid">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Attendance</h2>

        <button
          className="btn btn-outline-secondary"
          onClick={fetchAttendance}
          disabled={loading}
        >
          Refresh
        </button>
      </div>

      {/* Attendance filters */}
      <div className="card p-3 mb-4">
        <div className="row align-items-end">
          <div className="col-md-4 mb-2">
            <label className="form-label">
              Filter Attendance
            </label>

            <select
              className="form-select"
              value={filter}
              onChange={(e) => setFilter(e.target.value)}
            >
              <option value="today">Today's Attendance</option>
              <option value="all">All Attendance</option>
              <option value="date">Specific Date</option>
            </select>
          </div>

          {filter === 'date' && (
            <div className="col-md-4 mb-2">
              <label className="form-label">
                Select Date
              </label>

              <input
                type="date"
                className="form-control"
                value={selectedDate}
                onChange={(e) => setSelectedDate(e.target.value)}
              />
            </div>
          )}
        </div>
      </div>

      {/* Loading */}
      {loading && (
        <div className="alert alert-info">
          Loading attendance records...
        </div>
      )}

      {/* Error */}
      {error && (
        <div className="alert alert-danger">
          {error}

          <button
            className="btn btn-sm btn-danger ms-3"
            onClick={fetchAttendance}
          >
            Retry
          </button>
        </div>
      )}

      {/* Attendance records */}
      {!loading && !error && (
        <>
          <div className="mb-3">
            <strong>Total Records: {records.length}</strong>
          </div>

          {filter === 'date' && !selectedDate ? (
            <p className="text-muted">
              Please select a date to view attendance.
            </p>
          ) : (
            <AttendanceTable records={records} />
          )}
        </>
      )}
    </div>
  )
}

export default Attendance
