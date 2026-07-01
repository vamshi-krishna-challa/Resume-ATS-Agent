"""Job description keyword extraction."""

import re
from typing import List

COMMON_AI_KEYWORDS = [
    "python", "sql", "machine learning", "deep learning", "nlp", "llm",
    "rag", "langchain", "pytorch", "tensorflow", "aws", "spark",
    "data science", "research", "statistics", "time series"
]


def extract_jd_keywords(jd_text: str) -> List[str]:
    text = jd_text.lower()
    return sorted({kw for kw in COMMON_AI_KEYWORDS if re.search(r"\b" + re.escape(kw) + r"\b", text)})
