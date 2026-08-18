"""
Data Preprocessing Module for Customer Segmentation Analysis
"""
import pandas as pd
import numpy as np

def load_data(filepath: str) -> pd.DataFrame:
    """Load Superstore dataset from CSV file."""
    df = pd.read_csv(filepath, encoding='latin1')
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean data types, missing values, column names, and parse dates."""
    df = df.copy()
    
    # Strip whitespaces from column names
    df.columns = df.columns.str.strip()
    
    # Parse dates robustly
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'], format='mixed', errors='coerce')
    if 'Ship Date' in df.columns:
        df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='mixed', errors='coerce')
        
    # Remove any rows with missing essential fields
    df = df.dropna(subset=['Customer ID', 'Order Date', 'Sales'])
    
    # Ensure numeric types
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
    df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
    
    # Remove records with invalid or 0 sales
    df = df[df['Sales'] > 0]
    
    return df

def aggregate_customer_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate transaction data at the Customer ID level.
    """
    max_order_date = df['Order Date'].max()
    
    customer_df = df.groupby('Customer ID').agg(
        total_sales=('Sales', 'sum'),
        total_profit=('Profit', 'sum'),
        total_quantity=('Quantity', 'sum'),
        total_orders=('Order ID', 'nunique'),
        total_items=('Order ID', 'count'),
        avg_discount=('Discount', 'mean'),
        first_order_date=('Order Date', 'min'),
        last_order_date=('Order Date', 'max'),
        primary_segment=('Segment', lambda x: x.mode()[0] if not x.empty else 'Unknown'),
        primary_region=('Region', lambda x: x.mode()[0] if not x.empty else 'Unknown'),
        primary_state=('State', lambda x: x.mode()[0] if not x.empty else 'Unknown')
    ).reset_index()
    
    # Derived features
    customer_df['avg_order_value'] = customer_df['total_sales'] / customer_df['total_orders']
    customer_df['profit_margin'] = (customer_df['total_profit'] / customer_df['total_sales']) * 100
    customer_df['customer_tenure_days'] = (max_order_date - customer_df['first_order_date']).dt.days
    
    return customer_df

if __name__ == '__main__':
    df = load_data('dataset/Sample_ Superstore.csv')
    df_clean = clean_data(df)
    cust_df = aggregate_customer_data(df_clean)
    print(f"Loaded {len(df)} transactions.")
    print(f"Cleaned transactions: {len(df_clean)}")
    print(f"Aggregated {len(cust_df)} unique customers.")
