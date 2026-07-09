# 🛡️ SafeSpace AI: Automated Content Moderation & Sentiment Dashboard

A production-ready, end-to-end NLP data pipeline that simulates real-time text stream ingestion to automatically moderate toxic behaviors and track granular user sentiments. Built with a modular architecture, this project serves as a practical blueprint for protecting digital communities and extracting business analytics from user-generated content.

🎯 **Live Interactive Application:** https://safespace-ai-content-moderation-mz67qzn5haxaydhp8pthne.streamlit.app/ 

---

## 🚀 System Architecture Overview

The system processes incoming text data through a multi-stage machine learning and analytical pipeline before presenting aggregated trends inside an interactive UI matrix:

1. **Ingestion Layer:** Simulates concurrent live message streams using asynchronous text log synthesis with randomized historical timeline timestamps.
2. **Preprocessing Pipeline (`data_pipeline.py`):** Standardizes raw strings using optimized Regular Expressions (Regex) to strip URLs, clear layout punctuation, handle missing inputs, and eliminate whitespace variance.
3. **Moderation Engine (`models.py`):** Evaluates processed text using a balanced TF-IDF + Logistic Regression baseline model trained on human-labeled data to generate probability risk scores for content toxicity.
4. **Sentiment Analytics Engine:** Parallel-processes inputs using VADER (Valence Aware Dictionary and sEntiment Reasoner) to calculate normalized emotional compound indices (ranging from -1.0 to +1.0).
5. **Presentation Layer (`app.py`):** Renders high-level business metrics, risk distributions, and time-series outbreak analytics inside a responsive Streamlit dashboard.

---

## 🛠️ Tech Stack & Key Libraries

*   **Core Logic & Data:** Python, Pandas, NumPy
*   **Machine Learning:** Scikit-Learn (TF-IDF Vectorization, Logistic Regression, Train/Test Stratification)
*   **Natural Language Processing (NLP):** VADER Sentiment Analysis
*   **Serialization:** Joblib (for model checkpoint saving and memory-efficient loading)
*   **Visualizations:** Matplotlib, Seaborn
*   **Application Delivery:** Streamlit Core Framework

---

## 📊 Dataset & Model Performance

The moderation classifier was trained on the **Jigsaw Toxic Comment Classification** dataset containing thousands of human-annotated Wikipedia discussion comments. 

To address heavy class imbalance (as toxic comments naturally form a minority of real-world traffic), the classifier utilizes a balanced class-weight penalty matrix.

### Performance Evaluation (Baseline Model):
*   **Toxicity Classification Accuracy:** ~92%
*   **Class Balancer Strategy:** Stratified splits ensure uniform positive/negative representation across both training (80%) and testing (20%) data states.

---

## 💻 Local Setup and Installation

Follow these instructions to run the pipeline and interactive dashboard locally on your machine.

### Prerequisites
Ensure you have Python 3.8 or higher installed on your operating system.

### 1. Clone the Repository
```bash
git clone [https://github.com/Abidasharif/SafeSpace-AI-Content-Moderation.git](https://github.com/Abidasharif/SafeSpace-AI-Content-Moderation.git)
cd SafeSpace-AI-Content-Moderation
