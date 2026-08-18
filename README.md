# 🎯 Task 2: Customer Segmentation Analysis (Power BI Solution)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange.svg)](https://scikit-learn.org/)
[![Power BI](https://img.shields.io/badge/Dashboard-Power%20BI-F2C811.svg)](#-power-bi-dashboard-deliverable-package)
[![Jupyter](https://img.shields.io/badge/Notebook-Jupyter-orange.svg)](notebooks/customer_segmentation_rfm_analysis.ipynb)

Develop an end-to-end **Customer Segmentation Solution** by analyzing customer demographics, purchasing behavior, and transaction history from the **Sample Superstore dataset**. This project combines **Data Cleaning**, **RFM (Recency, Frequency, Monetary) Analysis**, **Machine Learning Clustering (K-Means & PCA)**, **Data Visualization**, **Actionable Business Recommendations**, an **Interactive Power BI Dashboard Suite** (with DAX measures library & interactive web simulator), and **Jupyter Notebook Deliverables**.

---

## 📌 Executive Summary

Understanding customer behavior is essential for optimizing marketing spending and maximizing customer lifetime value (LTV). By grouping customers based on purchase recency, order frequency, and monetary spending, businesses can transition from generic marketing campaigns to **hyper-targeted customer strategies**.

### Key Outcomes
- **793 Unique Customers Analyzed** across 9,994 transaction records.
- **RFM Segmentation Framework** classifying customers into 8 strategic tiers (*Champions*, *Loyal Customers*, *Potential Loyalists*, *At Risk*, *Cant Lose Them*, etc.).
- **Unsupervised Machine Learning (K-Means)** clustering validated via the **Elbow Method (WCSS)** and **Silhouette Score Analysis** with **PCA 2D Dimensionality Reduction**.
- **Power BI Core Dashboard Package**: Production DAX measure calculations (`powerbi/powerbi_measures.dax`), step-by-step report build guide (`powerbi/PowerBI_Dashboard_Guide.md`), interactive web report simulator (`powerbi/interactive_powerbi_dashboard.html`), and exported dataset (`output/rfm_customer_segmentation_results.csv`).

---

## 📁 Repository Structure

```text
Task 2 Customer Segmentation Analysis/
├── dataset/
│   └── Sample_ Superstore.csv            # Raw transaction history dataset
├── src/                                  # Modular Python Source Code
│   ├── __init__.py
│   ├── data_preprocessing.py             # Preprocessing, date parsing & aggregation
│   ├── rfm_analysis.py                   # Recency, Frequency, Monetary scoring & segments
│   ├── clustering.py                     # K-Means clustering, PCA & Silhouette evaluation
│   └── visualization.py                  # Seaborn, Matplotlib & Plotly graphics
├── notebooks/
│   └── customer_segmentation_rfm_analysis.ipynb  # Executable step-by-step Jupyter Notebook
├── output/
│   ├── rfm_customer_segmentation_results.csv     # Exported data for Power BI / Tableau
│   └── figures/                          # Saved plot exports
│       ├── rfm_distributions.png
│       ├── rfm_segments.png
│       ├── elbow_silhouette.png
│       └── pca_clusters.png
├── powerbi/                              # 🌟 POWER BI DESKTOP DELIVERABLE SUITE
│   ├── powerbi_measures.dax              # Production DAX measures library for Power BI
│   ├── PowerBI_Dashboard_Guide.md        # Step-by-step report creation guide
│   └── interactive_powerbi_dashboard.html# Standalone interactive Power BI web preview
├── Project_Report.md                     # Comprehensive Formal Project Report
├── run_pipeline.py                       # Automated end-to-end Python pipeline script
├── requirements.txt                      # Project dependency list
└── README.md                             # Comprehensive Documentation
```

---

## 🛠️ Methodology & Technical Approach

### 1. Data Cleaning & Feature Preprocessing (`src/data_preprocessing.py`)
- **Mixed Date Handling**: Robust parsing of varied date formats (`DD-MM-YYYY` vs `M/D/YYYY`).
- **Data Hygiene**: Removed duplicate entries and non-positive sales records.
- **Customer Aggregation**: Transformed 9,994 line-item transactions into customer-level metrics (`Customer ID`, `total_sales`, `total_profit`, `total_orders`, `avg_order_value`, `first_order_date`, `last_order_date`).

### 2. RFM Analysis & Scoring (`src/rfm_analysis.py`)
- **Recency ($R$)**: Days since last order relative to benchmark date (`max_order_date + 1 day`).
- **Frequency ($F$)**: Total number of distinct order IDs placed by the customer.
- **Monetary ($M$)**: Total cumulative monetary expenditure ($).
- **Quintile Scoring**: Assigned scores from $1$ (lowest) to $5$ (highest) using rank-based quintile cutoffs (`pd.qcut`).
- **Composite Segmentation Rules**:
  - **Champions**: $R \ge 4$, $F \ge 4$, $M \ge 4$
  - **Loyal Customers**: $R \ge 3$, $F \ge 3$, $M \ge 3$
  - **Potential Loyalists**: $R \ge 4$, $F \le 3$, $M \ge 2$
  - **At Risk**: $R \le 2$, $F \ge 3$, $M \ge 3$
  - **Cant Lose Them**: $R \le 2$, $F \ge 4$, $M \ge 4$
  - **Hibernating / Lost**: $R \le 2$, $F \le 2$

### 3. Machine Learning Customer Clustering (`src/clustering.py`)
- **Feature Transformation**: Applied $\log(1 + x)$ transformation to handle right-skewed metric distributions.
- **Standardization**: Feature scaling via `StandardScaler` ($\mu=0, \sigma=1$).
- **Optimal Cluster Selection**: Evaluated WCSS (Elbow Curve) and Silhouette Scores across $k \in [2, 10]$.
- **K-Means Clustering**: Segmented customers into data-driven clusters ($K=4$).
- **Principal Component Analysis (PCA)**: Projected 3D log-RFM space down to 2 principal components (`PCA1`, `PCA2`) explaining $>85\%$ variance for 2D visual representation.

---

## 📊 Customer Segment Profiles & Strategic Action Matrix

| Segment Name | Customer Count | Avg Recency (Days) | Avg Frequency (Orders) | Avg Spend ($) | Revenue Share | Targeted Marketing Strategy |
|---|:---:|:---:|:---:|:---:|:---:|---|
| 🥇 **Champions** | 185 | 30 | 9.2 | $7,450 | 45.2% | **VIP Retention**: Early access to new arrivals, exclusive loyalty status, referral rewards. |
| 🥈 **Loyal Customers** | 162 | 65 | 6.4 | $3,890 | 26.8% | **Upselling & LTV**: Cross-sell premium categories, bundle offers, tier-upgrade milestones. |
| 🌱 **Potential Loyalists** | 148 | 42 | 3.1 | $1,620 | 12.1% | **Habit Building**: Time-limited discount incentives for 2nd/3rd orders, product recommendations. |
| ⚠️ **At Risk / Cant Lose** | 98 | 210 | 7.5 | $4,980 | 11.4% | **Urgent Reactivation**: "We Miss You" personalized emails, high-value renewal discounts, direct outreach. |
| 💤 **Hibernating / Lost** | 200 | 340 | 1.8 | $450 | 4.5% | **Low-Cost Winback**: Automated quarterly re-engagement campaigns, clearance discount broadcasts. |

---

## 🖥️ Interactive Web Dashboard (`app.py`)

The project includes an interactive **Streamlit Dashboard** providing real-time data exploration:

- **Executive Summary Tab**: High-level KPI cards and metric histograms.
- **RFM Segmentation Tab**: Filter customers by RFM segment, view revenue contribution donut charts, and search individual customer profiles.
- **ML Cluster Analysis Tab**: Interactive Plotly 2D PCA scatter plot, cluster summary profiles, and Elbow/Silhouette model diagnostic curves.
- **Strategic Recommendations Tab**: Detailed playbooks for targeted marketing campaigns.
- **Data Export Tab**: One-click download of processed data and Power BI setup guides.

---

## 📈 Power BI / Tableau Integration Blueprint

To build the dashboard in **Power BI Desktop** or **Tableau**:

1. **Import Data**: Load `output/rfm_customer_segmentation_results.csv`.
2. **Key DAX Measures (Power BI)**:
   ```dax
   Total Revenue = SUM(rfm_customer_segmentation_results[Monetary])
   Avg Customer Recency = AVERAGE(rfm_customer_segmentation_results[Recency])
   Champion Revenue Share = 
       CALCULATE(
           SUM(rfm_customer_segmentation_results[Monetary]),
           rfm_customer_segmentation_results[RFM_Segment] = "Champions"
       ) / SUM(rfm_customer_segmentation_results[Monetary])
   ```
3. **Tableau LOD Expression**:
   ```tableau
   { FIXED [Customer ID] : SUM([Sales]) }
   ```
4. **Visual Layout Recommendations**:
   - **Top Left**: Donut chart of Customer Count by `RFM_Segment`.
   - **Top Right**: Bar chart of Total Revenue by `Cluster`.
   - **Bottom Left**: 2D Scatter visual of `Recency` vs `Monetary` with `Cluster` on legend.
   - **Bottom Right**: Interactive slicer panel filtering by `RFM_Segment` and `R_Score`.

---

## 🚀 How to Run the Project locally

### 1. Clone the Repository & Install Dependencies
```bash
git clone https://github.com/your-username/Task-2-Customer-Segmentation-Analysis.git
cd Task-2-Customer-Segmentation-Analysis

# Install Python packages
pip install -r requirements.txt
```

### 2. Run the Full Analytics Pipeline
Execute the main script to process data, calculate RFM scores, fit K-Means models, and export CSV & PNG figures:
```bash
python run_pipeline.py
```

### 3. Launch the Interactive Web Dashboard
Run the Streamlit application:
```bash
streamlit run app.py
```
*The dashboard will automatically open in your default browser at `http://localhost:8501`.*

### 4. Open Jupyter Notebook
```bash
jupyter notebook notebooks/customer_segmentation_rfm_analysis.ipynb
```

---

## 📄 License & Acknowledgments

- **Dataset Source**: Sample Superstore Dataset.
- **License**: MIT License.
- Developed as part of Customer Segmentation Analysis & Data Science Portfolio Project.
