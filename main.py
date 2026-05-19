from src.keyword_generator import generate_keywords
from src.keyword_ranker import rank_keywords
from src.keyword_clusterer import assign_clusters
from src.search_optimizer import optimize_keywords
from src.utils import save_results


def run_keyword_pipeline(topic: str, top_n: int = 20):
    """
    Run the full keyword optimization workflow.
    """
    generated_keywords = generate_keywords(topic)
    ranked_keywords = rank_keywords(generated_keywords, topic)
    clustered_keywords = assign_clusters(ranked_keywords)
    optimized_results = optimize_keywords(clustered_keywords, top_n=top_n)

    return optimized_results


if __name__ == "__main__":
    topic = "retail customer analytics"
    results = run_keyword_pipeline(topic, top_n=20)

    print("\nTop Optimized Keywords:\n")
    for item in results:
        print(
            f"{item['rank']}. {item['keyword']} "
            f"| Score: {item['score']} "
            f"| Intent: {item['intent']} "
            f"| Cluster: {item['cluster']}"
        )

    save_results(results, "data/sample_keyword_results.csv")
    print("\nResults saved to data/sample_keyword_results.csv")
