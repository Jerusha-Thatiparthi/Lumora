import pandas as pd
import os

def load_and_clean(output_file="cleaned_data.csv"):
    """
    Ask user for dataset path, clean it, and save as cleaned_data.csv
    in the current working directory.
    """
    dataset_path = input("📂 Enter the path to your dataset (CSV file): ")

    if not os.path.exists(dataset_path):
        return f"⚠️ File {dataset_path} not found."

    try:
        # Load dataset


        df = pd.read_csv(dataset_path, sep=None, engine="python", on_bad_lines="skip")

        print(f"✅ Loaded {dataset_path} with {len(df)} rows")

        # Cleaning steps
        df = df.drop_duplicates()
        df = df.dropna()
        df.columns = df.columns.str.strip()

        # Save inside current project folder
        output_path = os.path.join(os.getcwd(), output_file)
        df.to_csv(output_path, index=False)

        print(f"✨ Cleaned data saved to {output_path} ({len(df)} rows)")
        return f"Data cleaned and saved as {output_file} in your project folder."

    except Exception as e:
        return f"❌ Error during cleaning: {e}"
