
import pandas as pd
from sqlalchemy import create_engine, text

# --- CONFIG ---
DB_URL = "sqlite:///yield.db"
CSV_FILE = "Yield_of_Important_Crops_2019-20_Part_B.csv"
TABLE_NAME = "yield"

engine = create_engine(DB_URL)

def create_table():
    """Creates the 'yield' table in the database."""
    with engine.connect() as conn:
        conn.execute(text(f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            taluks TEXT,
            yield_of_cereals_kg_hectares_raice REAL,
            yield_of_cereals_kg_hectares_jowar REAL,
            yield_of_cereals_kg_hectares_bajra REAL,
            yield_of_cereals_kg_hectares_maize REAL,
            yield_of_cereals_kg_hectares_ragi REAL,
            yield_of_cereals_kg_hectares_wheat REAL,
            yield_of_cereals_kg_hectares_total_small_millets REAL,
            yield_of_cereals_kg_hectares_total_cereals_millets REAL
        );
        """))
    print(f"✅ Table '{TABLE_NAME}' created successfully.")

def load_data():
    """Loads data from the CSV file into the 'yield' table."""
    try:
        df = pd.read_csv(CSV_FILE)
        # Clean column names
        df.columns = [
            "taluks",
            "yield_of_cereals_kg_hectares_raice",
            "yield_of_cereals_kg_hectares_jowar",
            "yield_of_cereals_kg_hectares_bajra",
            "yield_of_cereals_kg_hectares_maize",
            "yield_of_cereals_kg_hectares_ragi",
            "yield_of_cereals_kg_hectares_wheat",
            "yield_of_cereals_kg_hectares_total_small_millets",
            "yield_of_cereals_kg_hectares_total_cereals_millets",
        ]
        # Replace 'NA' with None for proper NULL values in the database
        df.replace("NA", None, inplace=True)
        df.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)
        print("✅ Data loaded successfully.")
    except FileNotFoundError:
        print(f"❌ Error: The file '{CSV_FILE}' was not found.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    create_table()
    load_data()
