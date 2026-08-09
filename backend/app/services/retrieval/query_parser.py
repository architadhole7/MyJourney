from dataclasses import dataclass


@dataclass
class ParsedQuery:
    original_query: str
    entity_type: str | None = None
    keyword: str | None = None


def parse_query(query: str) -> ParsedQuery:
    """
    Parse a natural-language retrieval query.

    Simple rule-based parser for the MVP.
    """

    normalized = query.strip().lower()

    entity_type = None

    if "certificate" in normalized or "certification" in normalized:
        entity_type = "certificate"

    elif "project" in normalized:
        entity_type = "project"

    elif "internship" in normalized:
        entity_type = "internship"

    elif "skill" in normalized:
        entity_type = "skill"

    keyword = None

    keywords = [
        "artificial intelligence",
        "machine learning",
        "python",
        "java",
        "sql",
        "nlp",
        "cloud",
        "ai",
    ]

    for candidate in keywords:
        if candidate in normalized:
            keyword = candidate
            break

    return ParsedQuery(
        original_query=query,
        entity_type=entity_type,
        keyword=keyword,
    )