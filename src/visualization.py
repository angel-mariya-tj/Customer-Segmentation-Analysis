"""
Data Visualization Module for Customer Segmentation Analysis
"""
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# Set aesthetic visual theme
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'font.sans-serif': 'DejaVu Sans', 'figure.autolayout': True})

def plot_rfm_distributions(rfm_df: pd.DataFrame, save_path=None):
    """Plot histograms and KDE curves for Recency, Frequency, and Monetary metrics."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    # Recency
    sns.histplot(rfm_df['Recency'], kde=True, ax=axes[0], color='#2b5c8f')
    axes[0].set_title('Recency Distribution (Days)', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Recency (Days)')
    
    # Frequency
    sns.histplot(rfm_df['Frequency'], kde=True, ax=axes[1], color='#38a3a5')
    axes[1].set_title('Frequency Distribution (Orders)', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Frequency (Unique Orders)')
    
    # Monetary
    sns.histplot(rfm_df['Monetary'], kde=True, ax=axes[2], color='#e76f51')
    axes[2].set_title('Monetary Distribution ($)', fontsize=14, fontweight='bold')
    axes[2].set_xlabel('Monetary (Total Spend $)')
    
    plt.suptitle('Customer Metrics Distribution (RFM)', fontsize=16, fontweight='bold', y=1.05)
    
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
    return fig

def plot_rfm_segments(rfm_df: pd.DataFrame, save_path=None):
    """Bar plot of customer distribution across RFM Segments and Revenue contribution."""
    segment_stats = rfm_df.groupby('RFM_Segment').agg(
        Count=('Customer ID', 'count'),
        Total_Revenue=('Monetary', 'sum')
    ).reset_index().sort_values(by='Count', ascending=False)
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    
    ax2 = ax1.twinx()
    sns.barplot(data=segment_stats, x='RFM_Segment', y='Count', ax=ax1, hue='RFM_Segment', palette='Blues_r', alpha=0.85, legend=False)
    sns.lineplot(data=segment_stats, x='RFM_Segment', y='Total_Revenue', ax=ax2, color='#e63946', marker='o', linewidth=2.5)
    
    ax1.tick_params(axis='x', rotation=35)
    ax1.set_ylabel('Number of Customers', color='#1d3557', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Total Revenue ($)', color='#e63946', fontsize=12, fontweight='bold')
    plt.title('Customer Count & Revenue Contribution by Segment', fontsize=15, fontweight='bold', pad=15)
    
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
    return fig

def plot_elbow_and_silhouette(cluster_metrics: dict, save_path=None):
    """Plot Elbow Method (WCSS) and Silhouette score curve."""
    k_range = cluster_metrics['k_range']
    wcss = cluster_metrics['wcss']
    sil = cluster_metrics['silhouette_scores']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # WCSS
    ax1.plot(k_range, wcss, marker='o', linestyle='--', color='#1d3557', linewidth=2, markersize=8)
    ax1.set_title('Elbow Method (WCSS)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Number of Clusters (k)')
    ax1.set_ylabel('Within-Cluster Sum of Squares')
    
    # Silhouette Score
    ax2.plot(k_range, sil, marker='s', linestyle='-', color='#457b9d', linewidth=2, markersize=8)
    ax2.set_title('Silhouette Score Analysis', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Number of Clusters (k)')
    ax2.set_ylabel('Silhouette Score')
    
    plt.suptitle('Evaluating Optimal Number of Clusters (k)', fontsize=16, fontweight='bold', y=1.03)
    
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
    return fig

def plot_pca_clusters(rfm_clustered_df: pd.DataFrame, save_path=None):
    """Scatter plot of 2D PCA visual breakdown of K-Means clusters."""
    fig = plt.figure(figsize=(10, 7))
    sns.scatterplot(
        data=rfm_clustered_df,
        x='PCA1', y='PCA2',
        hue='Cluster',
        palette='Set2',
        s=70, alpha=0.8, edgecolor='k'
    )
    plt.title('2D PCA Projection of Customer Clusters', fontsize=15, fontweight='bold', pad=15)
    plt.xlabel('Principal Component 1')
    plt.ylabel('Principal Component 2')
    plt.legend(title='Cluster', bbox_to_anchor=(1.05, 1), loc='upper left')
    
    if save_path:
        plt.savefig(save_path, bbox_inches='tight', dpi=300)
    return fig

def plot_interactive_pca(rfm_clustered_df: pd.DataFrame):
    """Create an interactive Plotly 2D PCA scatter plot for Streamlit or Jupyter."""
    fig = px.scatter(
        rfm_clustered_df,
        x='PCA1', y='PCA2',
        color='Cluster',
        hover_data=['Customer ID', 'Recency', 'Frequency', 'Monetary', 'RFM_Segment'],
        title='Interactive 2D PCA Customer Clusters',
        color_continuous_scale=px.colors.sequential.Viridis
    )
    fig.update_layout(template='plotly_white')
    return fig
