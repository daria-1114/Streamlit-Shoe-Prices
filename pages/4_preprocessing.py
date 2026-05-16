import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Preprocessing & Scaling", layout="wide")
st.header("⚙️ 4. Categorical Encoding & Numerical Feature Scaling")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged']
    
    st.subheader("A. Categorical Data Encoding (Dummy Variable Transformation)")
    df_encoded = pd.get_dummies(df_m[['Gender', 'Tier']], drop_first=True)
    for col in df_encoded.columns:
        df_encoded[col] = df_encoded[col].astype(int)
    st.dataframe(df_encoded.head(8))
    
    st.subheader("B. Feature Scaling (Z-Score Standardization)")
    scaler = StandardScaler()
    scaled_feats = scaler.fit_transform(df_m[['Size', 'Price']])
    df_scaled = pd.DataFrame(scaled_feats, columns=['Scaled_Size', 'Scaled_Price'])
    st.dataframe(df_scaled.head(8))
else:
    st.error("Please visit the Home page first to initialize data.")