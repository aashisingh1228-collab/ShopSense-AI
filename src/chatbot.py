
import os
import json
import faiss
import pandas as pd

from groq import Groq
from sentence_transformers import SentenceTransformer


def load_ai_resources(project_path, api_key):

    rag_path = os.path.join(project_path, "rag", "embeddings")
    reports_path = os.path.join(project_path, "outputs", "reports")

    data_path = os.path.join(
        project_path,
        "data",
        "processed",
        "integrated_ecommerce_dataset.csv"
    )

    client = Groq(api_key=api_key)

    embedding_model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    faiss_index = faiss.read_index(
        os.path.join(rag_path, "shopsense_faiss.index")
    )

    with open(
        os.path.join(rag_path, "knowledge_documents.json"),
        "r",
        encoding="utf-8"
    ) as file:
        knowledge_documents = json.load(file)

    with open(
        os.path.join(reports_path, "business_metrics.json"),
        "r",
        encoding="utf-8"
    ) as file:
        business_metrics = json.load(file)

    ecommerce_data = pd.read_csv(data_path)

    return (
        client,
        embedding_model,
        faiss_index,
        knowledge_documents,
        business_metrics,
        ecommerce_data
    )


def analyze_business_data(question, df):

    q = question.lower()

    if any(word in q for word in [
        "best-selling", "bestselling", "top selling",
        "most sold", "best selling"
    ]):

        result = (
            df.groupby("product_id")
            .agg(
                units_sold=("order_item_id", "count"),
                revenue=("price", "sum")
            )
            .reset_index()
            .sort_values("units_sold", ascending=False)
            .head(10)
        )

        return (
            "Top 10 Best-Selling Products by Units Sold:\n"
            + result.to_string(index=False)
        )

    if "top" in q and "product" in q:

        result = (
            df.groupby("product_id")
            .agg(
                units_sold=("order_item_id", "count"),
                revenue=("price", "sum")
            )
            .reset_index()
            .sort_values("revenue", ascending=False)
            .head(10)
        )

        return (
            "Top 10 Products by Revenue:\n"
            + result.to_string(index=False)
        )

    if "revenue" in q and "month" in q:

        result = (
            df.groupby(["purchase_year", "purchase_month"])["price"]
            .sum()
            .reset_index(name="revenue")
            .sort_values(["purchase_year", "purchase_month"])
        )

        return "Monthly Revenue:\n" + result.to_string(index=False)

    if "category" in q and ("top" in q or "revenue" in q):

        result = (
            df.groupby("product_category_english")["price"]
            .sum()
            .reset_index(name="revenue")
            .sort_values("revenue", ascending=False)
            .head(10)
        )

        return (
            "Top 10 Product Categories by Revenue:\n"
            + result.to_string(index=False)
        )

    if "average order value" in q or "aov" in q:

        revenue = df.groupby("order_id")["price"].sum()
        return f"Average Order Value: R$ {revenue.mean():,.2f}"

    if "total orders" in q or "number of orders" in q:

        return f"Total Orders: {df['order_id'].nunique():,}"

    if "items sold" in q or "total items" in q:

        return f"Total Items Sold: {len(df):,}"

    if "delivery" in q and "performance" in q:

        result = df["delivery_performance"].value_counts(dropna=False)
        return "Delivery Performance:\n" + result.to_string()

    return None


def ask_shopsense_ai(
    question,
    client,
    embedding_model,
    faiss_index,
    knowledge_documents,
    business_metrics,
    ecommerce_data
):

    analytical_result = analyze_business_data(
        question,
        ecommerce_data
    )

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, indices = faiss_index.search(
        query_embedding.astype("float32"),
        min(3, faiss_index.ntotal)
    )

    retrieved_docs = [
        knowledge_documents[i]
        for i in indices[0]
        if i != -1 and i < len(knowledge_documents)
    ]

    rag_context = "\n\n".join(retrieved_docs)

    metrics_context = "\n".join([
        f"{key}: {value}"
        for key, value in business_metrics.items()
    ])

    analytical_context = (
        analytical_result
        if analytical_result
        else "No direct structured analysis was triggered."
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": """
You are ShopSense AI, an e-commerce business intelligence assistant.

Use the provided structured analysis, business metrics and retrieved
documents to answer questions.

Never invent numbers or facts.
If information is unavailable, say so clearly.
Revenue is not profit.
Give simple and concise answers.
"""
            },
            {
                "role": "user",
                "content": f"""
QUESTION:
{question}

STRUCTURED DATA ANALYSIS:
{analytical_context}

BUSINESS METRICS:
{metrics_context}

RETRIEVED BUSINESS DOCUMENTS:
{rag_context}
"""
            }
        ],
        temperature=0.2,
        max_completion_tokens=500
    )

    return response.choices[0].message.content
