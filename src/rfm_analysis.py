"""
RFM (Recency, Frequency, Monetary) Analysis Module
"""
import pandas as pd
import numpy as np

def calculate_rfm(df: pd.DataFrame, reference_date=None) -> pd.DataFrame:
    """
    Calculate Recency, Frequency, and Monetary metrics for each customer.
    
    Recency: Days since last order relative to reference_date
    Frequency: Number of unique orders
    Monetary: Sum of total sales spend
    """
    if reference_date is None:
        reference_date = df['Order Date'].max() + pd.Timedelta(days=1)
        
    rfm = df.groupby('Customer ID').agg(
        Recency=('Order Date', lambda x: (reference_date - x.max()).days),
        Frequency=('Order ID', 'nunique'),
        Monetary=('Sales', 'sum'),
        Total_Profit=('Profit', 'sum'),
        Avg_Order_Value=('Sales', lambda x: x.sum() / df.loc[x.index, 'Order ID'].nunique())
    ).reset_index()
    
    return rfm

def assign_rfm_scores(rfm_df: pd.DataFrame) -> pd.DataFrame:
    """
    Assign quintile scores (1 to 5) for Recency, Frequency, and Monetary metrics.
    """
    rfm = rfm_df.copy()
    
    # Recency score: lower recency (more recent) = higher score (5)
    rfm['R_Score'] = pd.qcut(rfm['Recency'].rank(method='first'), q=5, labels=[5, 4, 3, 2, 1]).astype(int)
    
    # Frequency score: higher frequency = higher score (5)
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), q=5, labels=[1, 2, 3, 4, 5]).astype(int)
    
    # Monetary score: higher monetary = higher score (5)
    rfm['M_Score'] = pd.qcut(rfm['Monetary'].rank(method='first'), q=5, labels=[1, 2, 3, 4, 5]).astype(int)
    
    # Combine RFM scores
    rfm['RFM_Cell'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
    rfm['RFM_Score'] = rfm['R_Score'] + rfm['F_Score'] + rfm['M_Score']
    
    # Segment assignment logic
    rfm['RFM_Segment'] = rfm.apply(segment_customer, axis=1)
    
    return rfm

def segment_customer(row) -> str:
    """Classify customer into actionable strategic business segments."""
    r = row['R_Score']
    f = row['F_Score']
    m = row['M_Score']
    
    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions'
    elif r >= 3 and f >= 3 and m >= 3:
        return 'Loyal Customers'
    elif r >= 4 and f <= 3 and m >= 2:
        return 'Potential Loyalists'
    elif r >= 4 and f == 1:
        return 'Promising / New'
    elif r == 3 and f >= 2 and m >= 2:
        return 'Needs Attention'
    elif r <= 2 and f >= 3 and m >= 3:
        return 'At Risk'
    elif r <= 2 and f >= 4 and m >= 4:
        return 'Cant Lose Them'
    elif r <= 2 and f <= 2:
        return 'Hibernating / Lost'
    else:
        return 'About to Sleep'

if __name__ == '__main__':
    from data_preprocessing import load_data, clean_data
    df = clean_data(load_data('dataset/Sample_ Superstore.csv'))
    rfm = calculate_rfm(df)
    rfm = assign_rfm_scores(rfm)
    print("RFM Analysis Sample:")
    print(rfm[['Customer ID', 'Recency', 'Frequency', 'Monetary', 'RFM_Cell', 'RFM_Segment']].head(10))
    print("\nSegment Distribution:")
    print(rfm['RFM_Segment'].value_counts())
