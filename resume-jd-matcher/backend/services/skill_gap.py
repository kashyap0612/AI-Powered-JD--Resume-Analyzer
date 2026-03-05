def calculate_skill_gap(jd_skills: list[str], resume_skills: list[str]) -> list[str]:
    return sorted(list(set(jd_skills) - set(resume_skills)))
