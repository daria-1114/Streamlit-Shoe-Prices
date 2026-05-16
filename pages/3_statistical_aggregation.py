import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Statistical Aggregations", layout="wide")
st.header("📊 3. Statistical Grouping, Aggregation & Visualizations")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged']
    
    st.subheader("Market Summary Statistics Grouped by Brand Portfolio")
    agg_df = df_m.groupby('Brand')['Price'].agg(['count', 'mean', 'min', 'max', 'std']).reset_index()
    agg_df.columns = ['Brand', 'Total Models', 'Average Price ($)', 'Min Price ($)', 'Max Price ($)', 'Std Dev ($)']
    st.dataframe(agg_df.sort_values(by='Average Price ($)', ascending=False))
    
    st.subheader("Visual Comparison of Brand Market Positions")
    fig, ax = plt.subplots(figsize=(10, 4))
    sorted_agg = agg_df.sort_values(by='Average Price ($)', ascending=True)
    ax.barh(sorted_agg['Brand'], sorted_agg['Average Price ($)'], color='skyblue', edgecolor='grey')
    ax.set_xlabel("Average Price (USD)")
    plt.tight_layout()
    st.pyplot(fig)
else:
    st.error("Please visit the Home page first to initialize data.")