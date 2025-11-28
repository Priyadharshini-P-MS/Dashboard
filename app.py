
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

@st.cache_data
def load_data(view_option):
    if view_option == "Quoted Narratives Only":
        return pd.read_csv("WitnessArchive_ICEChicago_QuotesOnly.csv")
    else:
        return pd.read_csv("WitnessArchive_ICEChicago_EmotionUpdated.csv")

# Sidebar toggle
view_option = st.sidebar.radio("Select View", ["All Narratives", "Quoted Narratives Only"])
df = load_data(view_option)

st.title("📊 Witness Archive: ICE Raids in Chicago — Emotion Dashboard")

# Donut Chart: Emotion Distribution
st.subheader(f"Emotion Distribution ({view_option})")
emotion_counts = df['emotion'].value_counts().reset_index()
emotion_counts.columns = ['Emotion', 'Count']
fig_donut = px.pie(emotion_counts, names='Emotion', values='Count', hole=0.4)
st.plotly_chart(fig_donut, use_container_width=True)

# Bar Chart: Number of Entries per Source
st.subheader("Top Sources by Entry Count")
top_sources = df['source'].value_counts().head(15).reset_index()
top_sources.columns = ['Source', 'Entries']
fig_bar = px.bar(top_sources, x='Source', y='Entries', text='Entries')
st.plotly_chart(fig_bar, use_container_width=True)

# Table Viewer
st.subheader("Narrative Viewer")
st.dataframe(df[['date', 'source', 'title', 'summary' if view_option == "All Narratives" else 'quoted_fragments', 'emotion', 'theme']])
