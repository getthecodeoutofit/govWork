from sqlalchemy import create_engine, inspect

engine = create_engine("sqlite:///r.db")
inspector = inspect(engine)

# List columns in 'rainfall' table
columns = inspector.get_columns('rainfall')
print("Columns in 'rainfall' table:")
for col in columns:
    print(f" - {col['name']} (type: {col['type']})")