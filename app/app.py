
import streamlit as st
import pandas as pd
import plotly.express as px
import os
import sys

st.set_page_config(
    page_title="ShopSense AI",
    page_icon="🛍️",
    layout="wide"
)

PROJECT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_PATH, "src"))

DATA_PATH = os.path.join(
    PROJECT_PATH,
    "data", "processed",
    "integrated_ecommerce_dataset.csv"
)

# ---------------- DATA LOADING ----------------

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["order_purchase_timestamp"] = pd.to_datetime(
        data["order_purchase_timestamp"], errors="coerce"
    )
    return data

df = load_data()

# ---------------- COMMON FUNCTIONS ----------------

def money(value):
    return f"R$ {value:,.2f}"


def unique_orders(data):
    return data.drop_duplicates("order_id")


# ---------------- HEADER ----------------

st.title("🛍️ ShopSense AI")
st.caption("AI-Powered E-Commerce Business Intelligence Platform")

st.sidebar.title("🛍️ ShopSense AI")
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Interactive Dashboard", "AI Business Assistant"]
)

# ---------------- HOME ----------------

if page == "Home":

    st.header("Welcome to ShopSense AI!")

    st.markdown("""
    Explore e-commerce performance through interactive analytics
    and AI-powered business intelligence.

    **Platform Features**
    - Interactive Business Dashboard
    - Product and Customer Analytics
    - Sales and Delivery Analysis
    - AI-Powered Business Assistant
    """)

    col1, col2, col3 = st.columns(3)
    col1.metric("Dataset Records", f"{len(df):,}")
    col2.metric("Unique Orders", f"{df['order_id'].nunique():,}")
    col3.metric("Unique Products", f"{df['product_id'].nunique():,}")


# ---------------- INTERACTIVE DASHBOARD ----------------

elif page == "Interactive Dashboard":

    st.header("📊 Interactive Business Dashboard")
    st.caption("Use the filters to dynamically explore business performance.")

    # SIDEBAR FILTERS

    st.sidebar.divider()
    st.sidebar.subheader("Dashboard Filters")

    min_date = df["order_purchase_timestamp"].min().date()
    max_date = df["order_purchase_timestamp"].max().date()

    date_range = st.sidebar.date_input(
        "Purchase Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    category_options = sorted(
        df["product_category_english"].dropna().unique().tolist()
    )

    selected_category = st.sidebar.multiselect(
        "Product Categories",
        category_options,
        default=[]
    )

    state_options = sorted(
        df["customer_state"].dropna().unique().tolist()
    )

    selected_states = st.sidebar.multiselect(
        "Customer States",
        state_options,
        default=[]
    )

    status_options = sorted(
        df["order_status"].dropna().unique().tolist()
    )

    selected_status = st.sidebar.multiselect(
        "Order Status",
        status_options,
        default=[]
    )

    delivery_options = sorted(
        df["delivery_performance"].dropna().unique().tolist()
    )

    selected_delivery = st.sidebar.multiselect(
        "Delivery Performance",
        delivery_options,
        default=[]
    )

    # APPLY FILTERS

    filtered_df = df.copy()

    if len(date_range) == 2:
        filtered_df = filtered_df[
            (filtered_df["order_purchase_timestamp"].dt.date >= date_range[0]) &
            (filtered_df["order_purchase_timestamp"].dt.date <= date_range[1])
        ]

    if selected_category:
        filtered_df = filtered_df[
            filtered_df["product_category_english"].isin(selected_category)
        ]

    if selected_states:
        filtered_df = filtered_df[
            filtered_df["customer_state"].isin(selected_states)
        ]

    if selected_status:
        filtered_df = filtered_df[
            filtered_df["order_status"].isin(selected_status)
        ]

    if selected_delivery:
        filtered_df = filtered_df[
            filtered_df["delivery_performance"].isin(selected_delivery)
        ]

    if filtered_df.empty:
        st.warning("No records found for the selected filters.")
        st.stop()

    # ---------------- KPI CALCULATIONS ----------------

    total_revenue = filtered_df["price"].sum()
    total_orders = filtered_df["order_id"].nunique()
    total_items = len(filtered_df)
    total_freight = filtered_df["freight_value"].sum()

    order_revenue = filtered_df.groupby("order_id")["price"].sum()
    average_order_value = order_revenue.mean()

    customer_orders = (
        filtered_df[["customer_unique_id", "order_id"]]
        .dropna()
        .drop_duplicates()
        .groupby("customer_unique_id")["order_id"]
        .nunique()
    )

    repeat_rate = (
        (customer_orders >= 2).sum() / len(customer_orders) * 100
        if len(customer_orders) else 0
    )

    review_data = unique_orders(filtered_df)
    average_rating = review_data["average_review_score"].mean()

    # ---------------- KPI DISPLAY ----------------

    st.subheader("Business Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Product Revenue", money(total_revenue))
    c2.metric("Total Orders", f"{total_orders:,}")
    c3.metric("Items Sold", f"{total_items:,}")
    c4.metric("Average Order Value", money(average_order_value))

    c5, c6, c7 = st.columns(3)

    c5.metric("Total Freight", money(total_freight))
    c6.metric("Repeat Customer Rate", f"{repeat_rate:.2f}%")
    c7.metric(
        "Average Review Rating",
        f"{average_rating:.2f}/5" if pd.notna(average_rating) else "N/A"
    )

    st.caption(
        "All KPIs are calculated from the currently filtered records. "
        "Revenue represents product sales, not profit."
    )

    st.divider()

    # ---------------- REVENUE TREND ----------------

    st.subheader("📈 Revenue Analytics")

    monthly = filtered_df.copy()
    monthly["Month"] = (
        monthly["order_purchase_timestamp"].dt.to_period("M").astype(str)
    )

    monthly_sales = (
        monthly.groupby("Month")["price"]
        .sum()
        .reset_index(name="Revenue")
        .sort_values("Month")
    )

    fig_monthly = px.line(
        monthly_sales,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        template="plotly_white"
    )

    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (R$)",
        hovermode="x unified"
    )

    st.plotly_chart(fig_monthly, use_container_width=True)

    # ---------------- CATEGORY AND STATE ----------------

    col1, col2 = st.columns(2)

    with col1:

        category_sales = (
            filtered_df.groupby("product_category_english")["price"]
            .sum()
            .nlargest(10)
            .reset_index(name="Revenue")
        )

        fig_category = px.bar(
            category_sales.sort_values("Revenue"),
            x="Revenue",
            y="product_category_english",
            orientation="h",
            title="Top 10 Categories by Revenue",
            template="plotly_white"
        )

        st.plotly_chart(fig_category, use_container_width=True)

    with col2:

        state_sales = (
            filtered_df.groupby("customer_state")["price"]
            .sum()
            .nlargest(10)
            .reset_index(name="Revenue")
        )

        fig_state = px.bar(
            state_sales.sort_values("Revenue"),
            x="Revenue",
            y="customer_state",
            orientation="h",
            title="Top 10 States by Revenue",
            template="plotly_white"
        )

        st.plotly_chart(fig_state, use_container_width=True)

    st.divider()

    # ---------------- ORDER ANALYTICS ----------------

    st.subheader("📦 Order & Delivery Analytics")

    order_data = unique_orders(filtered_df)

    col1, col2 = st.columns(2)

    with col1:

        status_data = (
            order_data["order_status"]
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["Order Status", "Orders"]

        fig_status = px.pie(
            status_data,
            names="Order Status",
            values="Orders",
            hole=0.45,
            title="Order Status Distribution",
            template="plotly_white"
        )

        st.plotly_chart(fig_status, use_container_width=True)

    with col2:

        delivery_data = (
            order_data["delivery_performance"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        delivery_data.columns = ["Delivery Performance", "Orders"]

        fig_delivery = px.pie(
            delivery_data,
            names="Delivery Performance",
            values="Orders",
            hole=0.45,
            title="Delivery Performance",
            template="plotly_white"
        )

        st.plotly_chart(fig_delivery, use_container_width=True)

    st.divider()

    # ---------------- PRODUCT AND SELLER ANALYTICS ----------------

    st.subheader("🏆 Product & Seller Performance")

    col1, col2 = st.columns(2)

    with col1:

        products = (
            filtered_df.groupby("product_id")
            .agg(
                Units_Sold=("order_item_id", "count"),
                Revenue=("price", "sum")
            )
            .nlargest(10, "Revenue")
            .reset_index()
        )

        fig_products = px.bar(
            products.sort_values("Revenue"),
            x="Revenue",
            y="product_id",
            orientation="h",
            hover_data=["Units_Sold"],
            title="Top 10 Products by Revenue",
            template="plotly_white"
        )

        st.plotly_chart(fig_products, use_container_width=True)

    with col2:

        sellers = (
            filtered_df.groupby("seller_id")["price"]
            .sum()
            .nlargest(10)
            .reset_index(name="Revenue")
        )

        fig_sellers = px.bar(
            sellers.sort_values("Revenue"),
            x="Revenue",
            y="seller_id",
            orientation="h",
            title="Top 10 Sellers by Revenue",
            template="plotly_white"
        )

        st.plotly_chart(fig_sellers, use_container_width=True)

    st.divider()

    # ---------------- CUSTOMER ANALYTICS ----------------

    st.subheader("👥 Customer Analytics")

    customer_data = (
        filtered_df.drop_duplicates("customer_unique_id")
        ["customer_state"]
        .value_counts()
        .reset_index()
    )

    customer_data.columns = ["State", "Customers"]

    fig_customers = px.bar(
        customer_data.head(10),
        x="State",
        y="Customers",
        title="Customers by State",
        template="plotly_white"
    )

    st.plotly_chart(fig_customers, use_container_width=True)

    # ---------------- DATA TABLE ----------------

    with st.expander("Explore Filtered Dataset"):

        st.write(f"Filtered records: {len(filtered_df):,}")

        st.dataframe(
            filtered_df.head(500),
            use_container_width=True
        )

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Filtered Data CSV",
            data=csv,
            file_name="shopsense_filtered_data.csv",
            mime="text/csv"
        )


# ---------------- AI BUSINESS ASSISTANT ----------------

elif page == "AI Business Assistant":

    st.header("🤖 AI Business Assistant")

    from chatbot import load_ai_resources, ask_shopsense_ai

    @st.cache_resource
    def initialize_ai():

        api_key = st.secrets["GROQ_API_KEY"]

        return load_ai_resources(PROJECT_PATH, api_key)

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

        st.error(f"Unable to initialize the AI assistant: {error}")
