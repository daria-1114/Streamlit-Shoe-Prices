import streamlit as st
import pandas as pd
import statsmodels.api as sm

st.set_page_config(page_title="Multiple Linear Regression", layout="wide")
st.header("📈 6. Price Determination via Multiple Linear Regression")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged']
    
    df_reg = df_m.copy()
    df_reg['Is_Men'] = (df_reg['Gender'] == 'Men').astype(int)
    df_reg = pd.get_dummies(df_reg, columns=['Tier'], drop_first=True)
    for col in df_reg.columns:
        if df_reg[col].dtype == 'bool':
            df_reg[col] = df_reg[col].astype(int)
            
    X_cols = ['Size', 'Is_Men']
    if 'Tier_Mid' in df_reg.columns: X_cols.append('Tier_Mid')
    if 'Tier_Premium' in df_reg.columns: X_cols.append('Tier_Premium')
    
    X = df_reg[X_cols]
    X = sm.add_constant(X)
    y = df_reg['Price']
    
    model = sm.OLS(y, X).fit()
    
    st.subheader("Empirical Parameter Estimates Summary Table")
    st.text(str(model.summary().tables[1]))
    
    st.subheader("Model Performance Indicators")
    col1, col2, col3 = st.columns(3)
    col1.metric("R-Squared (R²)", f"{model.rsquared:.4f}")
    col2.metric("Adjusted R² Metric", f"{model.rsquared_adj:.4f}")
    col3.metric("F-Stat P-Value", f"{model.f_pvalue:.3e}")
else:
    st.error("Please visit the Home page first to initialize data.")