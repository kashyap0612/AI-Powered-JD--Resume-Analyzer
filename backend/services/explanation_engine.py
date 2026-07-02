def explain_skill_alignment(jd_skills: list[str], resume_skills: list[str]) -> dict:
    jd_set = set(jd_skills)
    resume_set = set(resume_skills)
    return {
        "matched_skills": sorted(list(jd_set.intersection(resume_set))),
        "missing_skills": sorted(list(jd_set - resume_set)),
    }
