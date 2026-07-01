"""ATS-style keyword matching score."""

from typing import Dict, List


def ats_keyword_score(resume_text: str, jd_keywords: List[str]) -> Dict[str, object]:
    resume_lower = resume_text.lower()
    matched = [kw for kw in jd_keywords if kw.lower() in resume_lower]
    missing = [kw for kw in jd_keywords if kw.lower() not in resume_lower]
    score = round(100 * len(matched) / max(len(jd_keywords), 1), 2)
    return {"score": score, "matched": matched, "missing": missing}
