import { useState } from 'react'

const FeedbackForm = ({ onSubmit, context, submitted }) => {
  const [rating, setRating] = useState(5)
  const [comment, setComment] = useState('')

  if (!context?.resume_id || !context?.jd_id) return null

  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-4 text-xl font-semibold text-slate-800">4. Submit Feedback</h2>
      <div className="grid gap-3">
        <label className="text-sm font-medium text-slate-600">
          Rating (1-5)
          <input
            type="number"
            min="1"
            max="5"
            value={rating}
            onChange={(e) => setRating(Number(e.target.value))}
            className="mt-1 w-full rounded border p-2"
          />
        </label>
        <label className="text-sm font-medium text-slate-600">
          Comment
          <textarea
            value={comment}
            onChange={(e) => setComment(e.target.value)}
            className="mt-1 w-full rounded border p-2"
            rows="3"
          />
        </label>
      </div>
      <button
        onClick={() => onSubmit({ ...context, rating, comment, timestamp: new Date().toISOString() })}
        className="mt-4 rounded-lg bg-indigo-600 px-4 py-2 text-white"
      >
        Submit Feedback
      </button>
      {submitted && <p className="mt-2 text-sm text-emerald-600">Feedback submitted.</p>}
    </div>
  )
}

export default FeedbackForm
