function AttendanceTable({ records }) {
  return (
    <div className="card shadow-sm border-0">
      <div className="card-body">
        <h5 className="mb-3">Attendance Records</h5>

        <div className="table-responsive">
          <table className="table table-hover align-middle">
            <thead className="table-light">
              <tr>
                <th>Student ID</th>
                <th>Student Name</th>
                <th>Date</th>
                <th>Time</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              {records.length > 0 ? (
                records.map((record, index) => (
                  <tr key={record._id || `${record.student_id}-${record.date}-${index}`}>
                    <td>{record.student_id}</td>
                    <td>{record.student_name || 'N/A'}</td>
                    <td>{record.date}</td>
                    <td>{record.time}</td>
                    <td>
                      <span className="badge bg-success">
                        Present
                      </span>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5" className="text-center text-muted">
                    No attendance records found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

export default AttendanceTable