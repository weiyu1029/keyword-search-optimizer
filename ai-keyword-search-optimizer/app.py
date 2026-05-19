import pandas as pd
import streamlit as st

from src.keyword_generator import generate_keywords
from src.keyword_ranker import rank_keywords
from src.keyword_clusterer import assign_clusters
from src.search_optimizer import optimize_keywords
from src.utils import convert_to_csv


st.set_page_config(
    page_title="AI Keyword Search Optimizer",
    page_icon="🔎",
    layout="wide"
)

st.title("🔎 AI-Powered Keyword Search Optimizer")
st.write(
    "Generate, rank, and organize keyword ideas for search optimization, SEO, "
    "content planning, and business research. This demo uses Python-based rule logic "
    "and does not require an OpenAI API key."
)

with st.sidebar:
    st.header("Settings")
    topic = st.text_input(
        "Enter a topic",
        value="retail customer analytics",
        help="Example: business analyst jobs, insurance customer churn, retail dashboard"
    )
    top_n = st.slider("Number of results", min_value=5, max_value=50, value=20)
    show_all = st.checkbox("Show all generated keywords", value=False)

    st.markdown("---")
    st.caption("Built with Python, Pandas, and Streamlit.")

if topic.strip():
    generated_keywords = generate_keywords(topic)
    ranked_keywords = rank_keywords(generated_keywords, topic)
    clustered_keywords = assign_clusters(ranked_keywords)
    optimized_results = optimize_keywords(clustered_keywords, top_n=top_n)

    df = pd.DataFrame(optimized_results)

    total_keywords = len(generated_keywords)
    avg_score = round(df["score"].mean(), 1) if not df.empty else 0
    top_score = int(df["score"].max()) if not df.empty else 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Generated Keywords", total_keywords)
    col2.metric("Average Score", avg_score)
    col3.metric("Top Score", top_score)

    st.subheader("Top Optimized Keywords")
    st.dataframe(df, use_container_width=True)

    chart_df = df[["keyword", "score"]].set_index("keyword")
    st.subheader("Keyword Score Ranking")
    st.bar_chart(chart_df)

    st.subheader("Keyword Clusters")
    cluster_summary = (
        df.groupby("cluster")
        .agg(keyword_count=("keyword", "count"), average_score=("score", "mean"))
        .reset_index()
        .sort_values(by="keyword_count", ascending=False)
    )
    cluster_summary["average_score"] = cluster_summary["average_score"].round(1)
    st.dataframe(cluster_summary, use_container_width=True)

    st.subheader("Search Intent Breakdown")
    intent_summary = (
        df.groupby("intent")
        .agg(keyword_count=("keyword", "count"), average_score=("score", "mean"))
        .reset_index()
        .sort_values(by="keyword_count", ascending=False)
    )
    intent_summary["average_score"] = intent_summary["average_score"].round(1)
    st.dataframe(intent_summary, use_container_width=True)

    csv = convert_to_csv(df)
    st.download_button(
        label="Download Results as CSV",
        data=csv,
        file_name="keyword_optimization_results.csv",
        mime="text/csv"
    )

    if show_all:
        st.subheader("All Generated Keywords")
        all_df = pd.DataFrame({"keyword": generated_keywords})
        st.dataframe(all_df, use_container_width=True)
else:
    st.warning("Please enter a topic to generate keyword ideas.")
