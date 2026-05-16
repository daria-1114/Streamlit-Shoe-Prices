import streamlit as st
import pandas as pd

st.set_page_config(page_title="Shoe Retail Analysis Home", layout="wide")

st.title("👟 Shoe Retail & Market Expansion Analysis Framework")
st.write("---")

st.markdown("""
### Project Overview
Welcome to the corporate business intelligence system designed for analyzing footwear market structures and expansion possibilities. This application utilizes **Python Data Science frameworks** along with interactive web structures to process market parameters.

### Navigation Guide
Use the sidebar on the left to navigate through the mandatory project modules:
1. **Data Loading & Merging:** View raw data joined with corporate strategic metadata.
2. **Data Cleaning & Outliers:** Structural data audits and extreme values treatment.
3. **Statistical Aggregations:** Comparative analysis of competitor portfolios.
4. **Preprocessing:** Categorical variable encoding and normalization matrices.
5. **K-Means Clustering:** Advanced algorithmic market segmentation.
6. **Multiple Linear Regression:** Quantifying predictive pricing drivers.
""")

# Load and clean the raw file globally here
@st.cache_data
def load_base_data():
    df = pd.read_csv('Shoe prices.csv')
    df['Price'] = df['Price (USD)'].str.replace('$', '', regex=False).str.strip().astype(float)
    df['Size'] = df['Size'].str.replace('US ', '', regex=False).str.strip().astype(float)
    return df

# Initialize session state so data persists when clicking between pages
if 'df_merged' not in st.session_state:
    df_raw = load_base_data()
    brand_metadata = pd.DataFrame({
        'Brand': ['Nike', 'Adidas', 'Reebok', 'Converse', 'Puma', 'Vans', 'New Balance', 'Asics', 'Fila', 'Skechers'],
        'Country': ['USA', 'Germany', 'USA', 'USA', 'Germany', 'USA', 'USA', 'Japan', 'South Korea', 'USA'],
        'Tier': ['Premium', 'Premium', 'Mid', 'Budget', 'Mid', 'Budget', 'Premium', 'Premium', 'Budget', 'Budget']
    })
    st.session_state['df_merged'] = pd.merge(df_raw, brand_metadata, on='Brand', how='left')

st.success("✅ Operational dataset successfully initialized in Session Memory. You may now choose a module from the sidebar.")