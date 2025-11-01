import pandas as pd
from sqlalchemy import create_engine,inspect
from datetime import datetime

DB_URL = "sqlite:///r.db"
engine = create_engine(DB_URL)
insp = inspect(engine)
from sqlalchemy import text



def run_query(intent_data):
    intent = intent_data.get("intent")
    if intent == "compare_rainfall":
        states = intent_data.get("states", [])
        if len(states) < 2:
            print("⚠️ Need two states to compare rainfall.")
            return pd.DataFrame()
        
        s1, s2 = states[0], states[1]
        n = intent_data["years"]

        # Get max year safely
        with engine.connect() as conn:
            result = conn.execute(text("SELECT MAX(year) FROM rainfall")).fetchone()
            if result[0] is None:
                print("❌ No data in rainfall table.")
                return pd.DataFrame()
            max_year = result[0]
            min_year = max_year - n + 1

            s1, s2 = intent_data["states"]
            years = intent_data["years"]

            query = query = f"""
        SELECT subdivision AS state, year, AVG(rain_mm) AS avg_rainfall
        FROM rainfall
        WHERE (
            subdivision LIKE '%{s1}%'
            OR subdivision LIKE '%{s2}%'
        )
        AND year >= (SELECT MAX(year) - {years} + 1 FROM rainfall)
        GROUP BY subdivision, year
        ORDER BY subdivision, year;
        """

            df = pd.read_sql_query(query, conn)

            if df.empty:
                print("⚠️ No matching records found for the given states.")
                return df

        # Optional: group subregions by parent state name
            df["main_state"] = df["state"].apply(lambda x: s1 if s1 in x else s2 if s2 in x else x)
            grouped = df.groupby("main_state")["avg_rainfall"].mean().reset_index()

            print(grouped)
            return grouped

    else:
        print("❌ Unknown intent")
        return pd.DataFrame()