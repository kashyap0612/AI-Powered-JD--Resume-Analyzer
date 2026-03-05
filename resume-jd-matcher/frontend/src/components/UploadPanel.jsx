import { useState } from 'react'

const UploadPanel = ({ onUpload, loading }) => {
  const [resume, setResume] = useState(null)
  const [jdFile, setJdFile] = useState(null)

  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-4 text-xl font-semibold text-slate-800">1. Upload Documents</h2>
      <div className="grid gap-4 md:grid-cols-2">
        <label className="flex flex-col gap-2 text-sm font-medium text-slate-600">
          Resume (PDF only)
          <input type="file" accept=".pdf" onChange={(e) => setResume(e.target.files?.[0])} className="rounded border p-2" />
        </label>
        <label className="flex flex-col gap-2 text-sm font-medium text-slate-600">
          JD File (PDF, DOCX, TXT, IMAGE, URL file)
          <input type="file" onChange={(e) => setJdFile(e.target.files?.[0])} className="rounded border p-2" />
        </label>
      </div>
      <button
        onClick={() => onUpload(resume, jdFile)}
        disabled={!resume || !jdFile || loading}
        className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 text-white disabled:opacity-50"
      >
        {loading ? 'Uploading...' : 'Upload & Extract'}
      </button>
    </div>
  )
}

export default UploadPanel
