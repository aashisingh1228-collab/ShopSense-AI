# ShopSense AI – AI-Powered E-Commerce Business Intelligence Assistant

<p align="center">
  <a href="https://shopsense-ai-svfx6k3qvs3kvj3aixachw.streamlit.app/">
    <strong>🚀 LIVE DEMO – TRY SHOP SENSE AI</strong>
  </a>
</p>

## 📌 Project Overview

**ShopSense AI** is an AI-powered e-commerce analytics platform that combines interactive business dashboards with a conversational AI assistant. It helps users explore sales, customers, products, payments, and delivery performance using data analytics and Generative AI.

The project uses the Brazilian Olist E-Commerce dataset to transform raw business data into meaningful insights and answer business questions through a natural-language AI chatbot.

## 🚀 Live Application

**Try the application:**  
https://shopsense-ai-svfx6k3qvs3kvj3aixachw.streamlit.app/

## ✨ Key Features

### 1. Interactive Business Intelligence Dashboard
- Explore e-commerce sales and revenue.
- Analyze customer and product performance.
- Understand payment methods and delivery trends.
- Interactive charts and filters using Plotly.
- View important business KPIs.

### 2. AI-Powered Business Assistant
- Ask business questions in natural language.
- Get insights from the project knowledge base.
- Uses Retrieval-Augmented Generation (RAG).
- Uses sentence embeddings and FAISS for semantic retrieval.
- Generates conversational responses using the Groq API.

### 3. Data Analytics and Processing
- Data cleaning and preprocessing using Pandas.
- Integration of multiple e-commerce datasets.
- Business metrics and report generation.
- Data-driven analysis of sales and customer behavior.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data cleaning and analysis |
| Streamlit | Interactive web application |
| Plotly | Interactive visualizations |
| SQL / MySQL | Database concepts and analysis |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| RAG | Context-based question answering |
| Groq API | LLM-powered responses |
| Git & GitHub | Version control |

## 📊 Dataset Information

The project uses the Brazilian Olist E-Commerce dataset.

- Integrated dataset: **112,650 rows**
- Total columns: **66**
- Unique orders: **98,666**
- Unique products: **32,951**
- Unique customers: **95,420**
- Product categories: **72**
- Brazilian states: **27**

## 📈 Key Business Metrics

| Metric | Value |
|---|---:|
| Product Revenue | R$13,591,643.70 |
| Freight Revenue | R$2,251,909.54 |
| Total Revenue Including Freight | R$15,843,553.24 |
| Average Order Value | R$137.75 |

## 🧠 How ShopSense AI Works

1. **Data Collection:** Loads the Olist e-commerce datasets.
2. **Data Processing:** Cleans, transforms, and integrates the data using Pandas.
3. **Business Analytics:** Calculates KPIs and generates interactive visualizations.
4. **Knowledge Preparation:** Creates a searchable knowledge base and embeddings.
5. **Semantic Retrieval:** FAISS retrieves relevant information based on user questions.
6. **AI Response:** The LLM generates a conversational answer using the retrieved context.

## 📁 Project Structure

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
├── outputs/
│   ├── charts/
│   └── reports/
│
├── rag/
│   ├── documents/
│   └── embeddings/
│
├── src/
│   └── chatbot.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 💻 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/aashisingh1228-collab/ShopSense-AI.git
cd ShopSense-AI
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure your Groq API key**

Create the file `app/.streamlit/secrets.toml` and add:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

**6. Run the application**

```bash
streamlit run app/app.py
```

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:**  
https://shopsense-ai-svfx6k3qvs3kvj3aixachw.streamlit.app/

## 🎯 Learning Outcomes

- Practical experience with data cleaning and transformation.
- Building interactive dashboards with Streamlit and Plotly.
- Applying Generative AI to business analytics.
- Understanding embeddings, vector databases, and RAG.
- Developing a conversational AI assistant.
- Deploying a Python application to the cloud.

## 👩‍💻 Author

**Aashi Singh**  
B.Tech – Computer Science Engineering  
Interested in Data Analytics, Generative AI, and AI-powered applications.

**GitHub:** https://github.com/aashisingh1228-collab

---

⭐ If you find this project useful, consider giving the repository a star!