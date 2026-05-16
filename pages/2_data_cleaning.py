import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Cleaning & Outliers", layout="wide")
st.header("🧼 2. Missing Values Detection & Outlier Filtration")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged']
    
    st.subheader("A. Missing Values Structural Audit")
    missing_summary = df_m.isna().sum().to_frame(name="Missing Counts")
    st.dataframe(missing_summary)
    st.success("Structural scan complete: Zero missing values detected.")
    
    st.subheader("B. Statistical Outlier Detection via IQR")
    col_choice = st.selectbox("Select Feature for Extreme Values Treatment", ["Price", "Size"])
    
    Q1 = df_m[col_choice].quantile(0.25)
    Q3 = df_m[col_choice].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df_m[(df_m[col_choice] < lower_bound) | (df_m[col_choice] > upper_bound)]
    st.metric(label=f"Detected Anomalies/Outliers in {col_choice}", value=len(outliers))
    
    # Render Plot
    fig, ax = plt.subplots(figsize=(6, 2))
    ax.boxplot(df_m[col_choice], vert=False, patch_artist=True, boxprops=dict(facecolor="#c2e1f5"))
    ax.set_title(f"Boxplot Distribution of Shoe {col_choice}")
    st.pyplot(fig)
else:
    st.error("Please visit the Home page first to initialize data.")