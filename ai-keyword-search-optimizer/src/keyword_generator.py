import re
from typing import List


INTENT_MODIFIERS = [
    "strategy",
    "dashboard",
    "automation",
    "analytics",
    "insights",
    "tool",
    "platform",
    "software",
    "solution",
    "workflow",
    "optimization",
    "reporting",
    "forecasting",
    "benchmark",
    "best practices",
    "use cases",
    "examples",
    "template",
    "guide",
    "framework"
]

BUSINESS_MODIFIERS = [
    "customer",
    "market",
    "sales",
    "operations",
    "growth",
    "performance",
    "business",
    "competitive",
    "conversion",
    "retention",
    "revenue",
    "cost reduction",
    "process improvement",
    "decision making"
]

QUESTION_PATTERNS = [
    "how to improve {topic}",
    "what is {topic}",
    "best tools for {topic}",
    "best practices for {topic}",
    "how {topic} supports business decisions",
    "why {topic} matters",
    "{topic} examples",
    "{topic} template",
    "{topic} dashboard",
    "{topic} automation workflow"
]


def clean_topic(topic: str) -> str:
    """
    Normalize user input into a clean topic string.
    """
    topic = topic.lower().strip()
    topic = re.sub(r"[^a-z0-9\s\-]", "", topic)
    topic = re.sub(r"\s+", " ", topic)
    return topic


def generate_keywords(topic: str) -> List[str]:
    """
    Generate keyword ideas using rule-based expansion.
    This version does not use any external API.
    """
    topic = clean_topic(topic)

    if not topic:
        return []

    keywords = set()

    keywords.add(topic)

    for modifier in INTENT_MODIFIERS:
        keywords.add(f"{topic} {modifier}")
        keywords.add(f"{modifier} for {topic}")

    for modifier in BUSINESS_MODIFIERS:
        keywords.add(f"{modifier} {topic}")
        keywords.add(f"{topic} for {modifier}")

    for intent_modifier in INTENT_MODIFIERS[:10]:
        for business_modifier in BUSINESS_MODIFIERS[:10]:
            keywords.add(f"{business_modifier} {topic} {intent_modifier}")

    for pattern in QUESTION_PATTERNS:
        keywords.add(pattern.format(topic=topic))

    return sorted(keywords)
