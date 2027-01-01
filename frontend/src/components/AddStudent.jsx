function AddStudent({ onAddStudent, onCancel }) {
  const handleSubmit = (event) => {
    event.preventDefault()

    const formData = new FormData(event.target)

    const student = {
      student_id: formData.get('student_id').trim(),
      student_name: formData.get('student_name').trim(),
    }

    onAddStudent(student)
    event.target.reset()
  }

  return (
    <div className="card shadow-sm border-0 mb-4">
      <div className="card-body">
        <h5 className="mb-3">Register New Student</h5>

        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Student ID</label>
            <input
              type="text"
              name="student_id"
              className="form-control"
              placeholder="Enter student ID"
              required
              maxLength="30"
            />
          </div>

          <div className="mb-3">
            <label className="form-label">Student Name</label>
            <input
              type="text"
              name="student_name"
              className="form-control"
              placeholder="Enter student name"
              required
              minLength="2"
              maxLength="100"
            />
          </div>

          <button type="submit" className="btn btn-primary me-2">
            Register Student
          </button>

          <button
            type="button"
            className="btn btn-secondary"
            onClick={onCancel}
          >
            Cancel
          </button>
        </form>
      </div>
    </div>
  )
}

export default AddStudent