"""
Main Execution Pipeline for Customer Segmentation Analysis
"""
import os
import pandas as pd
from src.data_preprocessing import load_data, clean_data
from src.rfm_analysis import calculate_rfm, assign_rfm_scores
from src.clustering import fit_kmeans_clustering, get_cluster_profiles, find_optimal_clusters
from src.visualization import (
    plot_rfm_distributions,
    plot_rfm_segments,
    plot_elbow_and_silhouette,
    plot_pca_clusters
)

def run_full_pipeline(input_path='dataset/Sample_ Superstore.csv', output_dir='output'):
    print("=" * 60)
    print("Starting Customer Segmentation Analysis Pipeline")
    print("=" * 60)
    
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(os.path.join(output_dir, 'figures'), exist_ok=True)
    
    # 1. Data Cleaning
    print("[1/5] Loading & Preprocessing Dataset...")
    df_raw = load_data(input_path)
    df_clean = clean_data(df_raw)
    print(f" -> Raw Transactions: {len(df_raw)} | Cleaned Transactions: {len(df_clean)}")
    
    # 2. RFM Analysis
    print("[2/5] Performing RFM Calculation & Quintile Scoring...")
    rfm_base = calculate_rfm(df_clean)
    rfm_scored = assign_rfm_scores(rfm_base)
    print(f" -> Aggregated {len(rfm_scored)} unique customers.")
    
    # 3. K-Means Clustering
    print("[3/5] Fitting K-Means Machine Learning Clustering & PCA...")
    rfm_clustered, kmeans_model, pca_model = fit_kmeans_clustering(rfm_scored, n_clusters=4)
    cluster_profiles = get_cluster_profiles(rfm_clustered)
    print("\nCustomer Cluster Profiles Summary:")
    print(cluster_profiles.to_string(index=False))
    
    # 4. Generate Visualizations
    print("\n[4/5] Exporting Visual Charts...")
    plot_rfm_distributions(rfm_clustered, os.path.join(output_dir, 'figures', 'rfm_distributions.png'))
    plot_rfm_segments(rfm_clustered, os.path.join(output_dir, 'figures', 'rfm_segments.png'))
    
    _, features, _ = fit_kmeans_clustering(rfm_scored, 4)
    from src.clustering import prepare_features_for_clustering
    scaled_data, _, _ = prepare_features_for_clustering(rfm_scored)
    cluster_metrics = find_optimal_clusters(scaled_data)
    plot_elbow_and_silhouette(cluster_metrics, os.path.join(output_dir, 'figures', 'elbow_silhouette.png'))
    plot_pca_clusters(rfm_clustered, os.path.join(output_dir, 'figures', 'pca_clusters.png'))
    
    # 5. Export Results
    print("\n[5/5] Exporting Segmented Customer Dataset...")
    output_filepath = os.path.join(output_dir, 'rfm_customer_segmentation_results.csv')
    rfm_clustered.to_csv(output_filepath, index=False)
    print(f" -> Successfully exported results to '{output_filepath}'!")
    print("=" * 60)
    print("Pipeline Execution Complete!")
    print("=" * 60)

if __name__ == '__main__':
    run_full_pipeline()
