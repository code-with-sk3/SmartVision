function EditStudent({ student, onUpdate, onCancel }) {
  const handleSubmit = (event) => {
    event.preventDefault()

    const formData = new FormData(event.target)

    const updatedStudent = {
      student_name: formData.get('student_name').trim(),
    }

    onUpdate(student.student_id, updatedStudent)
  }

  return (
    <div className="card shadow-sm border-0 mb-4">
      <div className="card-body">
        <h5 className="mb-3">Edit Student</h5>

        <form onSubmit={handleSubmit}>
          <div className="mb-3">
            <label className="form-label">Student ID</label>

            <input
              type="text"
              className="form-control"
              value={student.student_id}
              disabled
            />
          </div>

          <div className="mb-3">
            <label className="form-label">Student Name</label>

            <input
              type="text"
              name="student_name"
              className="form-control"
              defaultValue={student.student_name}
              minLength="2"
              maxLength="100"
              required
            />
          </div>

          <button type="submit" className="btn btn-primary me-2">
            Update Student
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

export default EditStudent