import pandas as pd
import os

# Define file paths
data_dir = "/Users/adrielkourlate/Desktop/code/project election /data"
file_2007 = os.path.join(data_dir, "b5de8c5118fab4c029f7289c6a46fcf3ebfa0936d93d43805a734479294899.csv")
file_2012 = os.path.join(data_dir, "e9c9483d39e00030815089aca1e2939f9cb99a84b0136e43056790e47bb4f0.csv")
file_2017 = os.path.join(data_dir, "ca642c03c03b775fa08c48d200702048e9c68631e6851ffa34014af8195991.csv")
file_2022 = os.path.join(data_dir, "resultats-par-niveau-dpt-t1-france-entiere.csv")

def inspect_file(filepath, year):
    print(f"\n--- Inspecting data {year} ---")
    print(f"File: {os.path.basename(filepath)}")
    
    if not os.path.exists(filepath):
        print("File not found.")
        return

    try:
        df = pd.read_csv(filepath, sep=None, engine='python') 
        
        print(f"Dimensions: {df.shape}")
        print("Preview of the first 5 rows:")
        print(df.head())
        print("\nDetected columns:")
        print(df.columns.tolist()[:10]) # Print first 10 columns to avoid clutter
        
    except Exception as e:
        print(f"Error reading file: {e}")

# Inspect files
inspect_file(file_2007, "2007")
inspect_file(file_2012, "2012")
inspect_file(file_2017, "2017")
inspect_file(file_2022, "2022")
