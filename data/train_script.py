# train_script.py
import os
import sys

# Get current directory (should be data/)
current_dir = os.getcwd()
print(f"Current directory: {current_dir}")

# Path to CSV
csv_path = os.path.join(current_dir, 'dataset', 'student_dataset.csv')
print(f"CSV path: {csv_path}")
print(f"CSV exists: {os.path.exists(csv_path)}")

# Check what's in dataset folder
dataset_dir = os.path.join(current_dir, 'dataset')
if os.path.exists(dataset_dir):
    print(f"\nFiles in dataset folder:")
    for file in os.listdir(dataset_dir):
        print(f"  - {file}")
else:
    print(f"\nDataset folder not found at: {dataset_dir}")

# If CSV exists, load it
if os.path.exists(csv_path):
    print(f"\nLoading CSV...")
    try:
        import pandas as pd
        df = pd.read_csv(csv_path)
        print(f"Success! Loaded {len(df)} records")
        print("\nFirst 5 rows:")
        print(df.head())
    except Exception as e:
        print(f"Error loading CSV: {e}")
else:
    print(f"\nERROR: CSV not found at {csv_path}")
    
    # Try to find it anywhere
    print("\nSearching for CSV files in parent directories...")
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.csv'):
                full_path = os.path.join(root, file)
                print(f"Found CSV: {full_path}")