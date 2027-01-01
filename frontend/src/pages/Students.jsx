
import { useEffect, useState } from 'react'

import StudentTable from '../components/StudentTable'
import AddStudent from '../components/AddStudent'
import EditStudent from '../components/EditStudent'

import {
  getStudents,
  registerStudent,
  deleteStudent,
  updateStudent,
} from '../services/studentService'

function Students() {
  const [students, setStudents] = useState([])

  const [showAddForm, setShowAddForm] = useState(false)
  const [editingStudent, setEditingStudent] = useState(null)

  const [search, setSearch] = useState('')

  // Pagination state
  const [page, setPage] = useState(1)
  const [limit] = useState(10)
  const [totalPages, setTotalPages] = useState(1)
  const [totalStudents, setTotalStudents] = useState(0)

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  // Fetch students from backend
  const fetchStudents = async () => {
    try {
      setLoading(true)
      setError('')

      const data = await getStudents(page, limit)

      // Support both paginated and simple array responses
      const studentList = Array.isArray(data)
        ? data
        : data.students || data.data || []

      setStudents(studentList)

      const total = Number(
        data.total ??
        data.total_students ??
        data.total_records ??
        studentList.length
      )

      const pages = Number(
        data.total_pages ??
        Math.max(1, Math.ceil(total / limit))
      )

      setTotalStudents(total)
      setTotalPages(Math.max(1, pages))
    } catch (err) {
      console.error('Error fetching students:', err)
      setError(
        err.response?.data?.detail ||
        'Unable to load students. Please check your backend.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchStudents()
  }, [page])

  // Add student
  const handleAddStudent = async (student) => {
    try {
      await registerStudent(student)
      setShowAddForm(false)

      // Refresh current page
      await fetchStudents()
    } catch (err) {
      console.error('Error adding student:', err)
      alert(
        err.response?.data?.detail ||
        'Unable to register student.'
      )
    }
  }

  // Delete student
  const handleDeleteStudent = async (studentId) => {
    const confirmed = window.confirm(
      'Are you sure you want to delete this student?'
    )

    if (!confirmed) return

    try {
      await deleteStudent(studentId)

      // If the current page becomes empty, go to previous page
      if (students.length === 1 && page > 1) {
        setPage((currentPage) => currentPage - 1)
      } else {
        await fetchStudents()
      }
    } catch (err) {
      console.error('Error deleting student:', err)
      alert(
        err.response?.data?.detail ||
        'Unable to delete student.'
      )
    }
  }

  // Update student
  const handleUpdateStudent = async (updatedStudent) => {
    try {
      await updateStudent(
        editingStudent.student_id,
        updatedStudent
      )

      setEditingStudent(null)
      await fetchStudents()
    } catch (err) {
      console.error('Error updating student:', err)
      alert(
        err.response?.data?.detail ||
        'Unable to update student.'
      )
    }
  }

  // Search current page's students by ID or name
  const filteredStudents = students.filter((student) => {
    const studentId = String(student.student_id || '').toLowerCase()
    const studentName = String(student.student_name || '').toLowerCase()
    const searchText = search.toLowerCase().trim()

    return (
      studentId.includes(searchText) ||
      studentName.includes(searchText)
    )
  })

  return (
    <div className="container-fluid">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Students</h2>

        <button
          className="btn btn-primary"
          onClick={() => setShowAddForm(true)}
        >
          + Add Student
        </button>
      </div>

      {/* Search and refresh */}
      <div className="row mb-3">
        <div className="col-md-6 mb-2">
          <input
            type="text"
            className="form-control"
            placeholder="Search by student ID or name..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>

        <div className="col-md-6 text-md-end">
          <button
            className="btn btn-outline-secondary"
            onClick={fetchStudents}
            disabled={loading}
          >
            Refresh
          </button>
        </div>
      </div>

      {/* Add student form */}
      {showAddForm && (
        <div className="card p-3 mb-4">
          <AddStudent
            onAddStudent={handleAddStudent}
            onCancel={() => setShowAddForm(false)}
          />
        </div>
      )}

      {/* Edit student form */}
      {editingStudent && (
        <div className="card p-3 mb-4">
          <EditStudent
            student={editingStudent}
            onUpdate={handleUpdateStudent}
            onCancel={() => setEditingStudent(null)}
          />
        </div>
      )}

      {/* Loading */}
      {loading && (
        <div className="alert alert-info">
          Loading students...
        </div>
      )}

      {/* Error */}
      {error && (
        <div className="alert alert-danger">
          {error}
          <button
            className="btn btn-sm btn-danger ms-3"
            onClick={fetchStudents}
          >
            Retry
          </button>
        </div>
      )}

      {/* Student table */}
      {!loading && !error && (
        <>
          <StudentTable
            students={filteredStudents}
            onDelete={handleDeleteStudent}
            onEdit={setEditingStudent}
          />

          <div className="d-flex justify-content-between align-items-center mt-3">
            <span className="text-muted">
              Total students: {totalStudents}
            </span>

            <div className="d-flex align-items-center gap-2">
              <button
                className="btn btn-outline-primary btn-sm"
                disabled={page <= 1 || loading}
                onClick={() => setPage((current) => current - 1)}
              >
                Previous
              </button>

              <span>
                Page {page} of {totalPages}
              </span>

              <button
                className="btn btn-outline-primary btn-sm"
                disabled={page >= totalPages || loading}
                onClick={() => setPage((current) => current + 1)}
              >
                Next
              </button>
            </div>
          </div>

          {filteredStudents.length === 0 && (
            <p className="text-center text-muted mt-3">
              No students found.
            </p>
          )}
        </>
      )}
    </div>
  )
}

export default Students
