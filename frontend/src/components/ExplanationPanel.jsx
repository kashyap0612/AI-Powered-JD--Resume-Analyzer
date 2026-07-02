const ExplanationPanel = ({ result }) => {
  if (!result) return null
  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-2 text-xl font-semibold text-slate-800">Similarity Explanation</h2>
      <p className="text-slate-600">
        Similarity is explained using deterministic overlap between matched skills and missing skills,
        combined with semantic embedding similarity from resume and JD text.
      </p>
    </div>
  )
}

export default ExplanationPanel
