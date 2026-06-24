"""
Retail Mini ETL - Extract, Transform, Load pipeline
"""

import os
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import random


def create_synthetic_data():
    """Create synthetic orders data if raw data doesn't exist"""
    raw_dir = "data/raw"
    os.makedirs(raw_dir, exist_ok=True)
    
    raw_file = os.path.join(raw_dir, "orders.csv")
    
    if os.path.exists(raw_file):
        print(f"✓ Raw data already exists: {raw_file}")
        return
    
    print(f"→ Creating synthetic data: {raw_file}")
    
    # Sample products
    products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Desk Chair", "USB Cable", "Headphones"]
    
    # Generate ~30 orders
    orders = []
    start_date = datetime(2024, 1, 1)
    
    for i in range(30):
        order_id = f"ORD-{1001 + i}"
        order_date = (start_date + timedelta(days=random.randint(0, 180))).strftime("%Y-%m-%d")
        product = random.choice(products)
        
        # Simulate missing quantities (about 10% missing)
        quantity = "" if random.random() < 0.1 else random.randint(1, 10)
        
        unit_price = round(random.uniform(10, 500), 2)
        
        orders.append({
            "order_id": order_id,
            "order_date": order_date,
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price
        })
    
    df = pd.DataFrame(orders)
    df.to_csv(raw_file, index=False)
    print(f"✓ Created synthetic data with {len(df)} rows")


def extract():
    """Extract data from raw CSV"""
    raw_file = "data/raw/orders.csv"
    df = pd.read_csv(raw_file)
    print(f"→ Extracted {len(df)} rows from {raw_file}")
    return df


def transform(df):
    """Transform data: clean and enrich"""
    df = df.copy()
    
    # Fill missing quantities with 1
    df["quantity"] = df["quantity"].fillna(1)
    
    # Convert data types
    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(float)
    
    # Create revenue column
    df["revenue"] = df["quantity"] * df["unit_price"]
    
    print(f"→ Transformed {len(df)} rows")
    return df


def load(df):
    """Load data to CSV and SQLite"""
    # Create processed data directory
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("db", exist_ok=True)
    
    # Write to CSV
    csv_file = "data/processed/orders_clean.csv"
    df.to_csv(csv_file, index=False)
    print(f"✓ Loaded cleaned data to {csv_file}")
    
    # Write to SQLite
    db_file = "db/orders.db"
    conn = sqlite3.connect(db_file)
    df.to_sql("orders_clean", conn, if_exists="replace", index=False)
    conn.close()
    print(f"✓ Loaded cleaned data to {db_file} table 'orders_clean'")


def print_kpis(df):
    """Print key performance indicators"""
    print("\n" + "="*50)
    print("KPIs")
    print("="*50)
    
    total_orders = len(df)
    total_revenue = df["revenue"].sum()
    top_product = df.groupby("product")["revenue"].sum().idxmax()
    
    print(f"Total Orders:           {total_orders}")
    print(f"Total Revenue:          ${total_revenue:,.2f}")
    print(f"Top Product by Revenue: {top_product}")
    print("="*50 + "\n")


def main():
    """Run ETL pipeline"""
    print("\n" + "="*50)
    print("RETAIL MINI ETL PIPELINE")
    print("="*50 + "\n")
    
    # Extract
    create_synthetic_data()
    df = extract()
    
    # Transform
    df = transform(df)
    
    # Load
    load(df)
    
    # Print KPIs
    print_kpis(df)
    
    print("✓ ETL pipeline completed successfully!")


if __name__ == "__main__":
    main()
