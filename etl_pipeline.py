# etl_pipeline.py
import pandas as pd
import os

def run_etl_pipeline():
    """
    This function runs a complete ETL pipeline for e-commerce event data.
    1. EXTRACT: Loads raw data from a CSV file.
    2. TRANSFORM: Cleans, enriches, and filters the data.
    3. LOAD: Saves the processed data in a high-performance Parquet format.
    """
    
    # --- 1. EXTRACT ---
    source_file = '2020-Feb.csv'
    print(f"EXTRACT: Loading raw data from '{source_file}'...")
    
    if not os.path.exists(source_file):
        print(f"ERROR: Source file not found. Please download '{source_file}' first.")
        return

    df = pd.read_csv(source_file)
    print(f"EXTRACT: Loaded {len(df)} rows successfully.")

    # --- 2. TRANSFORM ---
    print("TRANSFORM: Starting data cleaning and transformation...")

    # Drop rows with missing values, which is a common data quality check.
    df.dropna(inplace=True)

    # Convert event_time to a proper datetime format for time-based analysis.
    df['event_time'] = pd.to_datetime(df['event_time'])

    # Enrich the data by creating new, valuable features (Feature Engineering).
    df['day_of_week'] = df['event_time'].dt.day_name()
    df['hour_of_day'] = df['event_time'].dt.hour
    
    # Filter out events we don't need for this analysis (e.g., remove 'remove_from_cart').
    relevant_events = ['view', 'cart', 'purchase']
    df_filtered = df[df['event_type'].isin(relevant_events)]
    
    print(f"TRANSFORM: Data cleaned and enriched. {len(df_filtered)} relevant events remaining.")

    # --- 3. LOAD ---
    # Save the final, clean data in Parquet format. Parquet is a standard for data lakes on AWS.
    output_file = 'processed_events.parquet'
    print(f"LOAD: Saving processed data to '{output_file}'...")
    df_filtered.to_parquet(output_file, index=False)
    print(f"LOAD: Success! ETL Pipeline finished.")

# This part allows the script to be run from the command line.
if __name__ == "__main__":
    run_etl_pipeline()