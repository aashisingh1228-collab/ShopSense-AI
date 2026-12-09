
import streamlit as st
import json
import os
import sys
import streamlit.components.v1 as components

st.set_page_config(
    page_title="ShopSense AI",
    page_icon="🛍️",
    layout="wide"
)

PROJECT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_PATH, "src"))

st.title("🛍️ ShopSense AI")
st.subheader("AI-Powered E-Commerce Business Intelligence Assistant")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Home", "Business Dashboard", "AI Business Assistant"]
)

if page == "Home":

    st.header("Welcome to ShopSense AI!")
    st.write(
        "Explore e-commerce performance and get AI-powered business insights."
    )

elif page == "Business Dashboard":

    st.header("📊 Business Performance Dashboard")

    metrics_file = os.path.join(
        PROJECT_PATH, "outputs", "reports", "business_metrics.json"
    )

    with open(metrics_file, "r", encoding="utf-8") as file:
        metrics = json.load(file)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", f"R$ {metrics['total_revenue']:,.2f}")
    col2.metric("Total Orders", f"{metrics['total_orders']:,}")
    col3.metric("Items Sold", f"{metrics['total_items_sold']:,}")
    col4.metric(
        "Average Order Value",
        f"R$ {metrics['average_order_value']:,.2f}"
    )

    col5, col6, col7 = st.columns(3)

    col5.metric("Total Freight", f"R$ {metrics['total_freight']:,.2f}")
    col6.metric(
        "Repeat Customer Rate",
        f"{metrics['repeat_customer_rate']}%"
    )
    col7.metric(
        "Average Review Rating",
        f"{metrics['average_review_rating']}/5"
    )

    st.divider()
    st.subheader("Business Analytics & Visualizations")

    charts_path = os.path.join(PROJECT_PATH, "outputs", "charts")

    chart_files = [
        ("Monthly Revenue Trend", "monthly_revenue_trend.html"),
        ("Top 10 Product Categories", "top_10_categories_revenue.html"),
        ("Customer Purchase Behaviour", "customer_purchase_behaviour.html"),
        ("Top 10 Sellers", "top_10_sellers_revenue.html"),
        ("Payment Method Distribution", "payment_method_distribution.html"),
        ("Delivery Performance", "delivery_performance.html"),
        ("Customer Review Sentiment", "customer_review_sentiment.html")
    ]

    for title, filename in chart_files:

        chart_path = os.path.join(charts_path, filename)

        if os.path.exists(chart_path):

            st.subheader(title)

            with open(chart_path, "r", encoding="utf-8") as file:
                chart_html = file.read()

            components.html(
                chart_html,
                height=500,
                scrolling=True
            )

        else:
            st.warning(f"Chart not found: {filename}")

elif page == "AI Business Assistant":

    st.header("🤖 AI Business Assistant")

    from chatbot import load_ai_resources, ask_shopsense_ai

    @st.cache_resource
    def initialize_ai():

        api_key = st.secrets["GROQ_API_KEY"]

        return load_ai_resources(
            PROJECT_PATH,
            api_key
        )

    try:

        (
            client,
            embedding_model,
            faiss_index,
            documents,
            metrics,
            ecommerce_data
        ) = initialize_ai()

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        question = st.chat_input("Ask a business question...")

        if question:

            st.session_state.chat_history.append(
                {"role": "user", "content": question}
            )

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Analyzing business data..."):

                    answer = ask_shopsense_ai(
                        question,
                        client,
                        embedding_model,
                        faiss_index,
                        documents,
                        metrics,
                        ecommerce_data
                    )

                st.markdown(answer)

            st.session_state.chat_history.append(
                {"role": "assistant", "content": answer}
            )

    except Exception as error:

        st.error(
            f"Unable to initialize the AI assistant: {error}"
        )
