import pandas as pd
df = pd.read_csv("data/zomato.csv")
log = {"raw_rows": len(df)}

# 1. rename messy column names
df = df.rename(columns={"approx_cost(for two people)": "cost_for_two",
                        "listed_in(type)": "listed_type",
                        "listed_in(city)": "listed_city"})

# 2. drop columns we do not need (also makes the file small for GitHub)
df = df.drop(columns=["url", "phone", "menu_item", "reviews_list", "dish_liked"])

# 3. clean rating: "3.9/5", "3.9 /5", "NEW", "-" -> number or blank
df["rate"] = (df["rate"].astype(str).str.replace("/5", "", regex=False).str.strip()
              .replace({"NEW": None, "-": None, "nan": None}))
df["rate"] = pd.to_numeric(df["rate"], errors="coerce")

# 4. clean cost: "1,200" -> 1200
df["cost_for_two"] = pd.to_numeric(df["cost_for_two"].astype(str).str.replace(",", "", regex=False),
                                   errors="coerce")
df["votes"] = pd.to_numeric(df["votes"], errors="coerce")

# 5. drop rows missing important fields
before = len(df)
df = df.dropna(subset=["location", "cuisines", "cost_for_two", "rest_type"])
log["rows_dropped_missing"] = before - len(df)

# 6. remove repeated restaurants (same name + address), keep the one with most votes
before = len(df)
df = df.sort_values("votes", ascending=False).drop_duplicates(subset=["name", "address"])
log["duplicates_removed"] = before - len(df)

# 7. new helpful columns
df["main_cuisine"] = df["cuisines"].str.split(",").str[0].str.strip()
df["price_band"] = pd.cut(df["cost_for_two"], [0, 300, 600, 1000, 100000],
                          labels=["Budget (up to 300)", "Mid (301-600)", "Premium (601-1000)", "Luxury (1000+)"])
df["rating_band"] = pd.cut(df["rate"], [0, 3, 3.5, 4, 5],
                           labels=["Low (up to 3)", "Average (3-3.5)", "Good (3.5-4)", "Excellent (4+)"])

log["clean_rows"] = len(df)
log["rows_with_rating"] = int(df["rate"].notna().sum())
df.to_csv("data/zomato_clean.csv", index=False)
print(log)
