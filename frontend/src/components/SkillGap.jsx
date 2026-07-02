const SkillsList = ({ title, items, color }) => (
  <div>
    <h3 className="mb-2 font-semibold text-slate-700">{title}</h3>
    <div className="flex flex-wrap gap-2">
      {items?.length ? items.map((s) => <span key={s} className={`rounded px-2 py-1 text-sm ${color}`}>{s}</span>) : <span className="text-sm text-slate-400">None</span>}
    </div>
  </div>
)

const SkillGap = ({ result }) => {
  if (!result) return null
  return (
    <div className="rounded-xl bg-white p-6 shadow">
      <h2 className="mb-4 text-xl font-semibold text-slate-800">Skill Alignment</h2>
      <div className="grid gap-4 md:grid-cols-2">
        <SkillsList title="Matched Skills" items={result.matched_skills} color="bg-emerald-100 text-emerald-800" />
        <SkillsList title="Missing Skills" items={result.missing_skills} color="bg-rose-100 text-rose-800" />
      </div>
    </div>
  )
}

export default SkillGap
