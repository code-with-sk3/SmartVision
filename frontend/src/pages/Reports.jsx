import { useEffect, useState } from 'react'
import { getAttendance } from '../services/studentService'

function Reports() {
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  const fetchReports = async () => {
    try {
      setLoading(true)
      setError('')

      const data = await getAttendance()

      const attendanceRecords = Array.isArray(data)
        ? data
        : data.attendance || data.records || []

      setRecords(attendanceRecords)
    } catch (error) {
      console.error(error)
      setError('Unable to load attendance reports.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchReports()
  }, [])

  const totalRecords = records.length

  const uniqueStudents = new Set(
    records.map((record) => record.student_id)
  ).size

  const attendanceDates = new Set(
    records.map((record) => record.date)
  ).size

  const presentRecords = records.filter(
    (record) => record.status === 'Present'
  ).length

  return (
    <div>
      <div className="d-flex justify-content-between align-items-center mb-4">
        <div>
          <h2>Attendance Reports</h2>
          <p className="text-muted mb-0">
            Overview of student attendance records.
          </p>
        </div>

        <button
          className="btn btn-outline-primary"
          onClick={fetchReports}
          disabled={loading}
        >
          Refresh Reports
        </button>
      </div>

      {loading && (
        <p className="text-primary">Loading reports...</p>
      )}

      {error && (
        <div className="alert alert-danger">{error}</div>
      )}

      {!loading && !error && (
        <div className="row">
          <div className="col-md-6 col-lg-3 mb-4">
            <div className="card shadow-sm border-0">
              <div className="card-body">
                <h6 className="text-muted">Total Records</h6>
                <h2 className="text-primary">{totalRecords}</h2>
              </div>
            </div>
          </div>

          <div className="col-md-6 col-lg-3 mb-4">
            <div className="card shadow-sm border-0">
              <div className="card-body">
                <h6 className="text-muted">Unique Students</h6>
                <h2 className="text-success">{uniqueStudents}</h2>
              </div>
            </div>
          </div>

          <div className="col-md-6 col-lg-3 mb-4">
            <div className="card shadow-sm border-0">
              <div className="card-body">
                <h6 className="text-muted">Attendance Dates</h6>
                <h2 className="text-info">{attendanceDates}</h2>
              </div>
            </div>
          </div>

          <div className="col-md-6 col-lg-3 mb-4">
            <div className="card shadow-sm border-0">
              <div className="card-body">
                <h6 className="text-muted">Present Records</h6>
                <h2 className="text-warning">{presentRecords}</h2>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default Reports