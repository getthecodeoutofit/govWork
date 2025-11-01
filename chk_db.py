from sqlalchemy import create_engine, inspect
import pandas as pd

engine = create_engine("sqlite:///r.db")
a = inspect(engine)
print("Tables in DB:")
print(engine)  # should list 'rainfall'

# Optional: peek at data
if 'rainfall' in a.get_table_names():
    df = pd.read_sql_query("SELECT * FROM rainfall LIMIT 5;", engine)
    print(df)
else:
    print("❌ No rainfall table found. You need to load CSV first.")
