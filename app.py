import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from models import ContentAnalyzer
from mock_stream import generate_live_stream_data

# 1. Page Configuration
st.set_page_config(page_title="SafeSpace AI Dashboard", layout="wide")
st.title("🛡️ SafeSpace AI: Automated Moderation & Sentiment Dashboard")

# 2. Lazy load the analyzer models
@st.cache_resource
def get_analyzer():
    return ContentAnalyzer()

analyzer = get_analyzer()

# 3. Sidebar: Sandbox Test Area
st.sidebar.header("🔍 Live Sandbox Mode")
user_input = st.sidebar.text_area("Type a comment to test live:")
if st.sidebar.button("Analyze Input"):
    if user_input:
        res = analyzer.analyze_comment(user_input)
        st.sidebar.write("### Analysis Result:")
        if res['is_toxic'] == 1:
            st.sidebar.error(f"⚠️ Toxic Content Flagged! Risk: {res['toxicity_score']:.1%}")
        else:
            st.sidebar.success("✅ Clean Content")
        st.sidebar.info(f"Sentiment: **{res['sentiment']}** (Score: {res['sentiment_score']})")

# 4. Main Body: Load Data Stream
if 'stream_df' not in st.session_state:
    st.session_state.stream_df = generate_live_stream_data(analyzer)

df = st.session_state.stream_df

if st.button("🔄 Refresh / Fetch New Live Logs"):
    st.session_state.stream_df = generate_live_stream_data(analyzer)
    st.rerun()

# 5. Core Metrics Layout
toxic_count = int(df['is_toxic'].sum())
total_count = len(df)
toxic_rate = toxic_count / total_count

col1, col2, col3 = st.columns(3)
col1.metric("Total Ingested Comments", total_count)
col2.metric("Flagged Toxic Comments", toxic_count, delta=f"{toxic_rate:.1%} Rate", delta_color="inverse")
col3.metric("Average Sentiment Index", f"{df['sentiment_score'].mean():.2f}")

# 6. Visual Analytics Section
st.write("## 📈 Trend Analysis")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("### Sentiment Distribution Balance")
    fig, ax = plt.subplots()
    sns.countplot(data=df, x='sentiment', palette='viridis', ax=ax)
    st.pyplot(fig)

with chart_col2:
    st.write("### Toxicity Flags Over Time (Hourly Distribution)")
    df['hour'] = df['timestamp'].dt.hour
    hourly_toxic = df.groupby('hour')['is_toxic'].sum().reset_index()
    fig2, ax2 = plt.subplots()
    sns.lineplot(data=hourly_toxic, x='hour', y='is_toxic', marker='o', color='red', ax=ax2)
    ax2.set_ylabel("Toxic Comments Logged")
    st.pyplot(fig2)

# 7. Low-Level Logs Table View
st.write("## 📝 Live System Activity Logs")
st.dataframe(df[['timestamp', 'text', 'sentiment', 'toxicity_score', 'is_toxic']].sort_values(by='timestamp', ascending=False), use_container_width=True)