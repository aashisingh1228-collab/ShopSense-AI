# ShopSense AI – AI-Powered E-Commerce Business Intelligence Assistant

An AI-powered e-commerce analytics application that transforms raw business data into meaningful insights through interactive dashboards, data analytics, and a conversational AI assistant.

## Project Overview

ShopSense AI combines data analytics and Generative AI to help users explore e-commerce business performance, understand sales trends, analyze customer behaviour, and interact with business data using natural language.

The project uses the Brazilian Olist E-Commerce dataset.

## Key Features

### 1. Interactive Business Intelligence Dashboard
- E-commerce sales and revenue analysis.
- Customer and product analytics.
- Category-wise sales performance.
- Payment method analysis.
- Delivery performance analysis.
- Interactive visualizations using Plotly.
- Business reports and analytical outputs.

### 2. AI-Powered Chatbot
- Conversational interaction with business information.
- Groq LLM integration.
- Natural language-based business queries.
- AI-powered assistance for understanding e-commerce data.

### 3. Retrieval-Augmented Generation (RAG)
- Document-based information retrieval.
- Sentence Transformer embeddings.
- FAISS vector search.
- Retrieval-supported AI responses.

### 4. Data Analytics Pipeline
- Raw dataset processing.
- Data cleaning and transformation.
- Integrated e-commerce dataset.
- Business metrics generation.
- Structured analytical reports.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Generative AI | Groq LLM |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Dataset | Brazilian Olist E-Commerce |

## Project Structure

```text
ShopSense-AI/
│
├── app/
│   ├── app.py
│   └── app_backup_before_interactive.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── rag/
│   ├── documents/
│   └── embeddings/
│
├── sql/
│
├── src/
│   └── chatbot.py
│
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

This project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains information about:
- Customers
- Orders
- Order items
- Payments
- Products
- Sellers
- Reviews
- Geolocation
- Product categories

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ShopSense-AI.git
cd ShopSense-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API credentials

Create a `.streamlit/secrets.toml` file and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never upload your API key to GitHub.

### 6. Run the application

```bash
streamlit run app/app.py
```

Open the local URL displayed in your terminal.

## Business Analytics

ShopSense AI includes analytical outputs such as:

- Monthly revenue trends
- Top-performing product categories
- Seller performance
- Customer purchase behaviour
- Payment distribution
- Delivery performance
- Customer review analysis

## Screenshots

Screenshots of the interactive dashboard and AI chatbot will be added here.

## Future Improvements

- Enhanced conversational analytics.
- More advanced RAG capabilities.
- Additional business performance metrics.
- Improved deployment and scalability.

## Author

**Aashi Singh**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/aashisingh1228-collab

---

*ShopSense AI – Turning E-Commerce Data into Business Intelligence.*
