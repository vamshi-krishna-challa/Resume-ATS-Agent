"""Truthful resume tailoring suggestions."""

from typing import List


def generate_tailoring_suggestions(missing_keywords: List[str]) -> List[str]:
    suggestions = []
    for kw in missing_keywords:
        suggestions.append(
            f"If you have real experience with {kw}, add it naturally to the skills or experience section. Do not fabricate it."
        )
    return suggestions
