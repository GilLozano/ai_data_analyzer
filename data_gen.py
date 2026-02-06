import pandas as pd
import random
import os
from datetime import datetime, timedelta

def generate_sales_csv(filename="data/sales.csv"):
    # 1. Create the 'data' directory if it does not exist to avoid errors
    if not os.path.exists('data'):
        os.makedirs('data')
        print("📁 Folder 'data' created.")

    # 2. Dummy data configuration
    products = [
        'Laptop Pro x15', 'Monitor Ultrawide 34', 'Teclado Mecánico RGB',
        'Mouse Ergonómico', 'Cable USB-C Fast Charge', 'Hub USB-C 7-in-1'
    ]
    
    records = []
    current_date = datetime.now()

    print(f"Generating records for {filename}...")

    # 3. Generate 100 rows of random data
    for _ in range(100):
        # Random date within the last 60 days
        date = current_date - timedelta(days=random.randint(0, 60))
        product = random.choice(products)
        quantity = random.randint(1, 10)
        
        # Base prices per product
        base_prices = {
            'Laptop Pro x15': 1500,
            'Monitor Ultrawide 34': 450,
            'Teclado Mecánico RGB': 120,
            'Mouse Ergonómico': 60,
            'Cable USB-C Fast Charge': 15,
            'Hub USB-C 7-in-1': 50
        }
        
        unit_price = base_prices[product]
        total = quantity * unit_price
        
        records.append([
            date.strftime("%Y-%m-%d"),
            product,
            quantity,
            unit_price,
            total
        ])

    # 4. Create DataFrame and save it
    df = pd.DataFrame(records, columns=['Date', 'Product', 'Quantity', 'Unit_Price', 'Total'])
    
    # Sort by date for meaningful analysis
    df = df.sort_values(by='Date')
    
    df.to_csv(filename, index=False)
    print(f"✅ Success! The file has been generated with {len(df)} records.")

if __name__ == "__main__":
    generate_sales_csv()