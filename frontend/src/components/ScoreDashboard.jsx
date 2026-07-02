const MetricCard = ({ label, value }) => (
  <div className="rounded-lg bg-slate-50 p-4">
    <p className="text-sm text-slate-500">{label}</p>
    <p className="text-2xl font-bold text-slate-800">{value}</p>
  </div>
)

const ScoreDashboard = ({ result }) => {
  if (!result) return null
  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-4 text-xl font-semibold text-slate-800">3. Evaluation Dashboard</h2>
      <div className="grid gap-4 md:grid-cols-4">
        <MetricCard label="Cosine Similarity" value={result.cosine_similarity} />
        <MetricCard label="Gemini Score" value={result.gemini_score} />
        <MetricCard label="Final Score" value={result.final_score} />
        <MetricCard label="Confidence" value={result.confidence} />
      </div>
    </div>
  )
}

export default ScoreDashboard
