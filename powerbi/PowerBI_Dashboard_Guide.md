# 📊 Power BI Dashboard Build Guide: Customer Segmentation Analysis

This guide provides step-by-step instructions for importing the processed customer dataset into **Power BI Desktop**, configuring DAX measures, and building an executive interactive Power BI dashboard report.

---

## 📁 1. Data Import & Model Setup

1. Open **Power BI Desktop**.
2. Click **Get Data -> Text/CSV** and select:
   `output/rfm_customer_segmentation_results.csv`
3. Verify data column types in Power Query Editor:
   - `Customer ID`: Text
   - `Recency`: Whole Number
   - `Frequency`: Whole Number
   - `Monetary`: Fixed Decimal Number ($)
   - `Total_Profit`: Fixed Decimal Number ($)
   - `Avg_Order_Value`: Fixed Decimal Number ($)
   - `R_Score`, `F_Score`, `M_Score`: Whole Number
   - `RFM_Cell`: Text
   - `RFM_Segment`: Text
   - `Cluster`: Whole Number (or Categorical Text)
   - `PCA1`, `PCA2`: Decimal Number
4. Click **Close & Apply**.

---

## 🧮 2. DAX Measures Configuration

Create a new calculated table named `_Measures` and add the DAX measures provided in [`powerbi/powerbi_measures.dax`](file:///c:/Users/ammua/Task%202%20Customer%20Segmentation%20Analysis/powerbi/powerbi_measures.dax).

Key measures to include:
- `Total Revenue = SUM(rfm_customer_segmentation_results[Monetary])`
- `Total Customers = DISTINCTCOUNT(rfm_customer_segmentation_results[Customer ID])`
- `Average Recency = AVERAGE(rfm_customer_segmentation_results[Recency])`
- `Average Frequency = AVERAGE(rfm_customer_segmentation_results[Frequency])`
- `Average Order Value = DIVIDE([Total Revenue], SUM(rfm_customer_segmentation_results[Frequency]), 0)`
- `Champions Revenue Share % = DIVIDE(CALCULATE([Total Revenue], rfm_customer_segmentation_results[RFM_Segment] = "Champions"), [Total Revenue], 0) * 100`

---

## 🎨 3. Dashboard Page Layout Blueprints

### Page 1: Executive KPI Overview 📊
- **Header**: Dark Slate (`#1E293B`) title banner with report title: *"Superstore Customer Segmentation Analysis"*.
- **Top Row (Card Visuals)**:
  - Card 1: `Total Revenue` formatted as Currency (`$2.30M`).
  - Card 2: `Total Customers` (`793`).
  - Card 3: `Avg Customer Recency` (`112.5 Days`).
  - Card 4: `Average Order Value` (`$322.45`).
- **Middle Left**: Donut chart of `Customer Count` by `RFM_Segment`.
- **Middle Right**: Bar chart of `Total Revenue` by `RFM_Segment` (colored by segment revenue contribution).
- **Bottom Canvas**: Heatmap / Matrix visual displaying average `Recency`, `Frequency`, and `Monetary` values across `RFM_Segment` groups.

### Page 2: RFM Deep-Dive & Targeted Marketing 🏷️
- **Slicers Panel (Left)**: Slicer by `RFM_Segment`, Slicer by `R_Score` (1 to 5), and Search Bar for `Customer ID`.
- **Visual 1**: Scatter plot of `Recency` (X-axis) vs `Monetary` (Y-axis), bubble size = `Frequency`, colored by `RFM_Segment`.
- **Visual 2**: Stacked column chart comparing `R_Score`, `F_Score`, and `M_Score` averages.
- **Table Visual**: Customer detail table listing `Customer ID`, `Recency`, `Frequency`, `Monetary`, `RFM_Segment`, `R_Score`, `F_Score`, `M_Score`.

### Page 3: Machine Learning Clusters (K-Means & PCA) 🤖
- **Visual 1 (PCA Scatter Plot)**: Scatter plot of `PCA1` vs `PCA2` colored by `Cluster`.
- **Visual 2**: Summary table showing `Cluster`, `Customer Count`, `Avg Recency`, `Avg Frequency`, `Avg Monetary`, and `Revenue Share %`.
- **Visual 3**: Treemap of Total Revenue broken down by `Cluster` and `RFM_Segment`.

---

## 🎨 4. Power BI Styling & Color Theme Guidelines

- **Primary Colors**:
  - Champions / VIP: Blue (`#2563EB`)
  - Loyal Customers: Teal (`#0D9488`)
  - Potential Loyalists: Amber (`#F59E0B`)
  - At Risk: Crimson (`#DC2626`)
  - Hibernating / Lost: Slate Gray (`#64748B`)
- **Canvas Background**: Light Gray (`#F8FAFC`).
- **Visual Containers**: White card background (`#FFFFFF`) with subtle 1px border (`#E2E8F0`) and 8px border radius.
