"""
Machine Learning Clustering Module (K-Means & PCA)
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.decomposition import PCA

def prepare_features_for_clustering(rfm_df: pd.DataFrame) -> tuple:
    """
    Log-transform right-skewed RFM features and standardize them.
    Returns (scaled_data, feature_names, transformed_df).
    """
    rfm = rfm_df.copy()
    
    # Log transformation (adding 1 to prevent log(0))
    rfm['Recency_log'] = np.log1p(rfm['Recency'])
    rfm['Frequency_log'] = np.log1p(rfm['Frequency'])
    rfm['Monetary_log'] = np.log1p(rfm['Monetary'])
    
    features = ['Recency_log', 'Frequency_log', 'Monetary_log']
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(rfm[features])
    
    return scaled_data, features, scaler

def find_optimal_clusters(scaled_data, max_k: int = 10) -> dict:
    """
    Compute Inertia (WCSS) and Silhouette Scores for k from 2 to max_k.
    """
    wcss = []
    silhouette_scores = []
    k_range = list(range(2, max_k + 1))
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(scaled_data)
        wcss.append(kmeans.inertia_)
        score = silhouette_score(scaled_data, kmeans.labels_)
        silhouette_scores.append(score)
        
    return {
        'k_range': k_range,
        'wcss': wcss,
        'silhouette_scores': silhouette_scores
    }

def fit_kmeans_clustering(rfm_df: pd.DataFrame, n_clusters: int = 4) -> tuple:
    """
    Fit K-Means clustering model and perform PCA for 2D visual mapping.
    Returns (rfm_df_with_clusters, kmeans_model, pca_model).
    """
    rfm = rfm_df.copy()
    scaled_data, features, scaler = prepare_features_for_clustering(rfm)
    
    # Fit K-Means
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    rfm['Cluster'] = kmeans.fit_predict(scaled_data)
    
    # Perform PCA for 2D visualization
    pca = PCA(n_components=2, random_state=42)
    pca_coords = pca.fit_transform(scaled_data)
    rfm['PCA1'] = pca_coords[:, 0]
    rfm['PCA2'] = pca_coords[:, 1]
    
    return rfm, kmeans, pca

def get_cluster_profiles(rfm_clustered_df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate summary statistics for each K-Means cluster.
    """
    profiles = rfm_clustered_df.groupby('Cluster').agg(
        Customer_Count=('Customer ID', 'count'),
        Avg_Recency=('Recency', 'mean'),
        Avg_Frequency=('Frequency', 'mean'),
        Avg_Monetary=('Monetary', 'mean'),
        Total_Revenue=('Monetary', 'sum'),
        Avg_Profit=('Total_Profit', 'mean')
    ).reset_index()
    
    profiles['Revenue_Share_%'] = (profiles['Total_Revenue'] / profiles['Total_Revenue'].sum()) * 100
    return profiles

if __name__ == '__main__':
    from data_preprocessing import load_data, clean_data
    from rfm_analysis import calculate_rfm, assign_rfm_scores
    
    df = clean_data(load_data('dataset/Sample_ Superstore.csv'))
    rfm = assign_rfm_scores(calculate_rfm(df))
    
    rfm_clustered, kmeans, pca = fit_kmeans_clustering(rfm, n_clusters=4)
    profiles = get_cluster_profiles(rfm_clustered)
    print("Cluster Profiling:")
    print(profiles)
