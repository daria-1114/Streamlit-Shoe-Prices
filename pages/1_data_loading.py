import streamlit as st

st.set_page_config(page_title="Data Loading & Merging", layout="wide")
st.header("📋 1. Data Loading, Inspection & Brand Merging")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged']
    
    st.subheader("Enriched Strategic Dataset After Left Join Operation")
    st.write("This table shows the footwear product data combined with external corporate tier classifications:")
    st.dataframe(df_m.head(15))
    st.metric("Total Records Loaded", len(df_m))
else:
    st.error("Please visit the Home page (main.py) first to initialize the dataset.")