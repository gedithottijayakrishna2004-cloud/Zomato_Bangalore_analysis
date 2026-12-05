import pandas as pd, sqlite3
df = pd.read_csv("data/zomato_clean.csv")
con = sqlite3.connect("zomato.db")
df.to_sql("zomato", con, if_exists="replace", index=False)
print("Loaded", len(df), "rows into zomato.db")
