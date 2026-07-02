const JDSelector = ({ jds, selectedIndex, onSelect, onContinue }) => {
  if (!jds?.length) return null

  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-4 text-xl font-semibold text-slate-800">2. Select Extracted Job Description</h2>
      <div className="space-y-2">
        {jds.map((jd, idx) => (
          <button
            key={`${jd.company}-${jd.role}-${idx}`}
            onClick={() => onSelect(idx)}
            className={`w-full rounded-lg border p-3 text-left ${selectedIndex === idx ? 'border-indigo-600 bg-indigo-50' : 'border-slate-200'}`}
          >
            {jd.company || 'Unknown Company'} — {jd.role || 'Unknown Role'}
          </button>
        ))}
      </div>
      <button
        onClick={onContinue}
        disabled={selectedIndex === null}
        className="mt-4 rounded-lg bg-emerald-600 px-4 py-2 text-white disabled:opacity-50"
      >
        Evaluate Selected JD
      </button>
    </div>
  )
}

export default JDSelector
