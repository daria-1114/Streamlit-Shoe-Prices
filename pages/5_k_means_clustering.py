import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="K-Means Clustering", layout="wide")
st.header("🤖 5. Strategic Market Segmentation via K-Means Clustering")

if 'df_merged' in st.session_state:
    df_m = st.session_state['df_merged'].copy()
    
    k_clusters = st.slider("Select Number of Strategic Competitive Segments (k)", min_value=2, max_value=6, value=3)
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df_m[['Size', 'Price']])
    
    kmeans = KMeans(n_clusters=k_clusters, random_state=42, n_init=10)
    df_m['Cluster'] = kmeans.fit_predict(X_scaled)
    
    st.subheader("Discovered Strategic Cluster Centers (True Group Centroids)")
    cluster_profiles = df_m.groupby('Cluster')[['Size', 'Price']].mean().reset_index()
    cluster_counts = df_m.groupby('Cluster').size().to_frame('Model Count').reset_index()
    summary_cluster = pd.merge(cluster_profiles, cluster_counts, on='Cluster')
    st.dataframe(summary_cluster)
    
    st.subheader("Visual Mapping of Strategic Product Clusters")
    fig, ax = plt.subplots(figsize=(8, 4))
    scatter = ax.scatter(df_m['Size'], df_m['Price'], c=df_m['Cluster'], cmap='viridis', alpha=0.7, edgecolors='k')
    ax.set_xlabel("Shoe Size (US)")
    ax.set_ylabel("Price (USD)")
    legend = ax.legend(*scatter.legend_elements(), title="Segments")
    ax.add_artist(legend)
    st.pyplot(fig)
else:
    st.error("Please visit the Home page first to initialize data.")