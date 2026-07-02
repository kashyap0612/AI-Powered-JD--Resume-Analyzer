import axios from 'axios'

const apiClient = axios.create({
  baseURL: 'http://127.0.0.1:8000',
})

export const uploadFiles = async (resumeFile, jdFile) => {
  const formData = new FormData()
  formData.append('resume', resumeFile)
  formData.append('job_description_file', jdFile)
  const { data } = await apiClient.post('/upload', formData)
  return data
}

export const evaluateMatch = async (payload) => {
  const { data } = await apiClient.post('/evaluate', payload)
  return data
}

export const submitFeedback = async (payload) => {
  const { data } = await apiClient.post('/feedback', payload)
  return data
}
