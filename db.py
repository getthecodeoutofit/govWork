from sqlalchemy import create_engine, text, inspect
import pandas as pd

# --- CONFIG ---
DB_URL = "sqlite:///r.db"
engine = create_engine(DB_URL)
ins = inspect(engine)

def create_tables():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS rainfall (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subdivision TEXT,
            state TEXT,
            year INT,
            rainfall FLOAT,
            source_resource_id TEXT,
            retrieved_at TEXT,
            raw_row_index INT
        );
        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS crop_production (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            state TEXT,
            district TEXT,
            crop TEXT,
            season TEXT,
            year INT,
            area_ha FLOAT,
            production_tonnes FLOAT,
            source_resource_id TEXT,
            retrieved_at TEXT,
            raw_row_index INT
        );
        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS dataset_sources (
            resource_id TEXT PRIMARY KEY,
            title TEXT,
            ministry TEXT,
            url TEXT,
            last_fetched TEXT
        );
        """))
    print("✅ Tables created successfully.")

def load_data():
    # assumes CSVs are ready from earlier fetch scripts
    rain = pd.read_csv("rainfall_tidy.csv")
    # crop = pd.read_csv("crop_production_tidy.csv")

    rain.to_sql("rainfall", engine, if_exists="replace", index=False)
    # crop.to_sql("crop_production", engine, if_exists="replace", index=False)
    print("✅ Data loaded successfully.")

if __name__ == "__main__":
    create_tables()
    load_data()
