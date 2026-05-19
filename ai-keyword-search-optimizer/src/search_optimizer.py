from typing import Dict, List


def remove_duplicate_keywords(keywords: List[Dict]) -> List[Dict]:
    """
    Remove duplicate keywords while preserving ranking order.
    """
    seen = set()
    unique_results = []

    for item in keywords:
        normalized_keyword = item["keyword"].strip().lower()

        if normalized_keyword not in seen:
            unique_results.append(item)
            seen.add(normalized_keyword)

    return unique_results


def optimize_keywords(keywords: List[Dict], top_n: int = 20) -> List[Dict]:
    """
    Return the top N optimized keyword results.
    """
    unique_keywords = remove_duplicate_keywords(keywords)
    optimized = unique_keywords[:top_n]

    for index, item in enumerate(optimized, start=1):
        item["rank"] = index

    return optimized
