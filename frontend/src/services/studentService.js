
import api from './api'

// Student APIs

export const getStudents = async (page = 1, limit = 10) => {
  const response = await api.get('/students', {
    params: { page, limit },
  })

  return response.data
}

export const registerStudent = async (student) => {
  const response = await api.post('/students/register', student)
  return response.data
}

export const getStudentById = async (studentId) => {
  const response = await api.get(`/students/${studentId}`)
  return response.data
}

export const updateStudent = async (studentId, student) => {
  const response = await api.put(`/students/${studentId}`, student)
  return response.data
}

export const deleteStudent = async (studentId) => {
  const response = await api.delete(`/students/${studentId}`)
  return response.data
}

// Attendance APIs

export const getAttendance = async () => {
  const response = await api.get('/attendance')
  return response.data
}

export const getTodayAttendance = async () => {
  const response = await api.get('/attendance/today')
  return response.data
}

export const getAttendanceByDate = async (date) => {
  const response = await api.get(`/attendance/date/${date}`)
  return response.data
}

export const getStudentAttendance = async (studentId) => {
  const response = await api.get(`/attendance/student/${studentId}`)
  return response.data
}

export const getStudentAttendanceSummary = async (studentId) => {
  const response = await api.get(
    `/attendance/student/${studentId}/summary`
  )

  return response.data
}
