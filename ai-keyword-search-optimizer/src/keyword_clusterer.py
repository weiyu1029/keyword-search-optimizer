from typing import Dict, List


CLUSTER_RULES = {
    "Analytics": ["analytics", "insights", "analysis", "data"],
    "Dashboard & Reporting": ["dashboard", "reporting", "report"],
    "Automation": ["automation", "workflow", "process improvement"],
    "Strategy": ["strategy", "growth", "competitive", "decision making"],
    "Customer & Market": ["customer", "market", "sales", "retention", "conversion"],
    "Tools & Software": ["tool", "software", "platform", "solution"],
    "Learning & Research": ["guide", "examples", "template", "best practices", "what", "how", "why"]
}


def assign_cluster(keyword: str) -> str:
    """
    Assign a keyword to a business-oriented keyword cluster.
    """
    keyword_lower = keyword.lower()

    for cluster, terms in CLUSTER_RULES.items():
        if any(term in keyword_lower for term in terms):
            return cluster

    return "General"


def assign_clusters(ranked_keywords: List[Dict]) -> List[Dict]:
    """
    Add cluster labels to ranked keyword results.
    """
    clustered = []

    for item in ranked_keywords:
        updated_item = item.copy()
        updated_item["cluster"] = assign_cluster(updated_item["keyword"])
        clustered.append(updated_item)

    return clustered
