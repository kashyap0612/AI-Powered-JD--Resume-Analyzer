import { useState } from 'react'
import UploadPanel from './components/UploadPanel'
import JDSelector from './components/JDSelector'
import ScoreDashboard from './components/ScoreDashboard'
import SkillGap from './components/SkillGap'
import ExplanationPanel from './components/ExplanationPanel'
import Suggestions from './components/Suggestions'
import FeedbackForm from './components/FeedbackForm'
import { evaluateMatch, submitFeedback, uploadFiles } from './api/apiClient'

function App() {
  const [loading, setLoading] = useState(false)
  const [uploadData, setUploadData] = useState(null)
  const [selectedIndex, setSelectedIndex] = useState(null)
  const [result, setResult] = useState(null)
  const [feedbackSubmitted, setFeedbackSubmitted] = useState(false)

  const handleUpload = async (resume, jd) => {
    try {
      setLoading(true)
      const data = await uploadFiles(resume, jd)
      setUploadData(data)
      setSelectedIndex(null)
      setResult(null)
      setFeedbackSubmitted(false)
    } catch (error) {
      alert(error?.response?.data?.detail || 'Upload failed')
    } finally {
      setLoading(false)
    }
  }

  const handleEvaluate = async () => {
    if (!uploadData || selectedIndex === null) return
    try {
      const data = await evaluateMatch({
        resume_id: uploadData.resume_id,
        jd_document_id: uploadData.jd_document_id,
        jd_index: selectedIndex,
      })
      setResult(data)
    } catch (error) {
      alert(error?.response?.data?.detail || 'Evaluation failed')
    }
  }

  const handleFeedback = async (payload) => {
    try {
      await submitFeedback(payload)
      setFeedbackSubmitted(true)
    } catch (error) {
      alert(error?.response?.data?.detail || 'Feedback failed')
    }
  }

  return (
    <main className="mx-auto max-w-5xl space-y-6 p-6">
      <h1 className="text-3xl font-bold text-slate-800">Resume–JD Matcher</h1>
      <UploadPanel onUpload={handleUpload} loading={loading} />
      <JDSelector
        jds={uploadData?.extracted_jds || []}
        selectedIndex={selectedIndex}
        onSelect={setSelectedIndex}
        onContinue={handleEvaluate}
      />
      <ScoreDashboard result={result} />
      <SkillGap result={result} />
      <ExplanationPanel result={result} />
      <Suggestions result={result} />
      <FeedbackForm
        context={{ resume_id: uploadData?.resume_id, jd_id: uploadData?.jd_document_id }}
        onSubmit={handleFeedback}
        submitted={feedbackSubmitted}
      />
    </main>
  )
}

export default App
