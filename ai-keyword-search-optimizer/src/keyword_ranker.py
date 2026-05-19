from typing import Dict, List


HIGH_VALUE_TERMS = {
    "analytics": 20,
    "dashboard": 18,
    "automation": 18,
    "optimization": 16,
    "strategy": 15,
    "insights": 15,
    "forecasting": 14,
    "reporting": 13,
    "performance": 12,
    "revenue": 12,
    "customer": 10,
    "business": 10,
    "workflow": 10,
    "decision": 10,
    "market": 8,
    "sales": 8,
    "operations": 8,
    "template": 6,
    "examples": 6,
    "guide": 6
}


def classify_intent(keyword: str) -> str:
    """
    Classify keyword search intent using simple rules.
    """
    keyword_lower = keyword.lower()

    if any(term in keyword_lower for term in ["how", "what", "why", "guide", "best practices"]):
        return "Informational"
    if any(term in keyword_lower for term in ["tool", "software", "platform", "solution"]):
        return "Commercial"
    if any(term in keyword_lower for term in ["automation", "workflow", "process improvement"]):
        return "Operational"
    if any(term in keyword_lower for term in ["strategy", "growth", "revenue", "competitive"]):
        return "Strategic"

    return "General"


def calculate_score(keyword: str, topic: str) -> int:
    """
    Score each keyword based on topic match, business relevance, and length.
    """
    keyword_lower = keyword.lower()
    topic_terms = topic.lower().split()

    score = 40

    for term in topic_terms:
        if term in keyword_lower:
            score += 5

    for term, weight in HIGH_VALUE_TERMS.items():
        if term in keyword_lower:
            score += weight

    word_count = len(keyword_lower.split())

    if 3 <= word_count <= 7:
        score += 12
    elif word_count > 10:
        score -= 8

    if keyword_lower.startswith(("how", "what", "why", "best")):
        score += 5

    return max(score, 0)


def rank_keywords(keywords: List[str], topic: str) -> List[Dict]:
    """
    Rank generated keywords by calculated score.
    """
    ranked = []

    for keyword in keywords:
        ranked.append({
            "keyword": keyword,
            "score": calculate_score(keyword, topic),
            "intent": classify_intent(keyword)
        })

    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)

    for index, item in enumerate(ranked, start=1):
        item["rank"] = index

    return ranked
