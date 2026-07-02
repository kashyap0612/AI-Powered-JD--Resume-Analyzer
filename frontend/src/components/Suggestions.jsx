const Suggestions = ({ result }) => {
  if (!result) return null

  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-3 text-xl font-semibold text-slate-800">Gemini Improvement Suggestions</h2>
      <ul className="list-disc space-y-1 pl-5 text-slate-700">
        {result.improvements?.map((item, idx) => <li key={idx}>{item}</li>)}
      </ul>
    </div>
  )
}

export default Suggestions
