NORMALIZATION_MAP = {
    "c++": "cpp",
    "c plus plus": "cpp",
    "machine learning": "ml",
    "ml": "ml",
    "node.js": "nodejs",
}


def normalize_skills(skills: list[str]) -> list[str]:
    normalized = []
    for skill in skills:
        value = skill.strip().lower()
        if not value:
            continue
        normalized.append(NORMALIZATION_MAP.get(value, value))
    return sorted(list(set(normalized)))
