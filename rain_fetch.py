# save as fetch_rainfall.py
import requests, io, pandas as pd, datetime

API_KEY = "579b464db66ec23bdd00000174088544a2b041f64dcabcf3d074bc25"
RESOURCE_ID = "3f373930-3085-40dd-8c70-fe0f421415e9"   # from your curl
LIMIT = 1000
URL = f"https://api.data.gov.in/resource/{RESOURCE_ID}?api-key={API_KEY}&format=csv&limit={LIMIT}"

resp = requests.get(URL, timeout=30)
resp.raise_for_status()
raw_csv = resp.content.decode('utf-8')

# provenance
retrieved_at = datetime.datetime.utcnow().isoformat() + "Z"

# load with pandas
df = pd.read_csv(io.StringIO(raw_csv))

# Examine columns
print("Columns:", df.columns.tolist()[:30])

# Assume columns include Sub-division and columns like "2002 (in millimetre)"
# Normalize column names: extract year from columns that start with a year
year_cols = []
for c in df.columns:
    c_str = str(c).strip()
    if c_str[:4].isdigit():         # naive check
        year_cols.append(c)

# melt wide -> long
id_vars = [c for c in df.columns if c not in year_cols]
rain_long = df.melt(id_vars=id_vars, value_vars=year_cols,
                    var_name='year_col', value_name='rain_mm')

# extract year integer
rain_long['year'] = rain_long['year_col'].str.extract(r'(\d{4})').astype(int)

# keep provenance columns
rain_long['source_resource_id'] = RESOURCE_ID
rain_long['retrieved_at'] = retrieved_at
rain_long['original_row_index'] = rain_long.index

# quick cleanup: rename subdivision
if 'Sub-division' in rain_long.columns:
    rain_long = rain_long.rename(columns={'Sub-division': 'subdivision'})

# show a sample
print(rain_long[['subdivision','year','rain_mm','source_resource_id']].head())
# save tidy file
rain_long.to_csv("rainfall_tidy.csv", index=False)
