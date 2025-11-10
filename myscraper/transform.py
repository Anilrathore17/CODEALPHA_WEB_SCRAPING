import pandas as pd
import json

# Define the input file from our Scrapy project
input_file = 'quotes.json'
# Define the output file for our cleaned data
output_file = 'quotes_cleaned.csv'

print(f"Starting data transformation process...")

try:
    # 1. EXTRACT: Load the JSON file into a Pandas DataFrame
    # 'orient=records' tells Pandas our JSON is a list of dictionaries
    df = pd.read_json(input_file, orient='records')
    print(f"Successfully loaded {len(df)} records from {input_file}.")

    # --- 2. TRANSFORM: Clean the data ---
    
    # T1: Clean the 'text' column
    # The scraped text has smart quotes “ and ”. Let's remove them.
    df['text'] = df['text'].str.replace('“', '', regex=False)
    df['text'] = df['text'].str.replace('”', '', regex=False)
    # Also, remove any leading/trailing whitespace
    df['text'] = df['text'].str.strip()
    
    # T2: Handle missing authors
    # If any 'author' fields were missing (None/NaN), fill them with 'Unknown'
    df['author'] = df['author'].fillna('Unknown')
    print("Cleaned text and handled missing authors.")

    # T3: Remove duplicate quotes
    # We check for duplicates based *only* on the 'text' column
    initial_count = len(df)
    # keep='first' means it keeps the first one it finds and drops the rest
    df = df.drop_duplicates(subset=['text'], keep='first')
    removed_count = initial_count - len(df)
    print(f"Removed {removed_count} duplicate quotes.")

    # T4: Create a new feature (new column)
    # Let's calculate and store the length of each quote
    df['quote_length'] = df['text'].str.len()
    print("Added new 'quote_length' column.")
    

    # --- 3. LOAD: Save the cleaned data to a new file ---
    
    # Save as a CSV file. 
    # index=False stops Pandas from saving the row numbers (0, 1, 2...)
    # as a separate column in our CSV.
    df.to_csv(output_file, index=False)

    print(f"\nSUCCESS!")
    print(f"Cleaned data has been saved to {output_file}.")
    print("\nFinal Data Head (first 5 rows):")
    print(df.head())


except FileNotFoundError:
    print(f"ERROR: The file {input_file} was not found.")
    print("Please make sure this script is in the same folder as quotes.json.")
except Exception as e:
    print(f"An error occurred: {e}")