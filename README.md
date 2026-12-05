# Bangalore Restaurants Analysis (Zomato)

*Tools:* Python (Pandas), SQL (SQLite), Tableau Public
*Data:* Zomato Bangalore Restaurants, Kaggle (by Himanshu Poddar). 51,717 raw rows.

## 1. Business problem
A person wants to open a restaurant in Bangalore. Which areas, cuisines and price ranges get the best ratings and the most customers?

## 2. Data cleaning (02_clean_data.py)
•⁠  ⁠Renamed messy column names and dropped unused columns (url, phone, menu_item, reviews_list, dish_liked)
•⁠  ⁠Converted rating text ("3.9/5", "NEW") into numbers
•⁠  ⁠Converted cost text ("1,200") into numbers
•⁠  ⁠Dropped 569 rows missing location, cuisine, cost or restaurant type
•⁠  ⁠Removed 38,766 repeated listings. The same restaurant appears once for each listing category, so duplicates were removed by name and address, keeping the one with most votes
•⁠  ⁠Result: 12,382 unique restaurants, of which 9,410 have a rating

## 3. Key findings (04_analysis.sql)
•⁠  ⁠*Price:* average rating rises with price. Budget 3.55, Mid 3.57, Premium 3.71, Luxury 4.11
•⁠  ⁠*Table booking:* restaurants with booking average 4.11, without booking 3.57
•⁠  ⁠*Online ordering:* small difference, 3.65 with online ordering, 3.59 without
•⁠  ⁠*Cuisines:* North Indian (2,990) and South Indian (1,472) have the most restaurants but average about 3.55. Desserts (3.82), Cafe (3.77) and Continental (3.89) are rated higher
•⁠  ⁠*Areas:* Whitefield has the most restaurants (872) but is not among the best rated. Indiranagar is strong on both: 522 restaurants, 3.79 average rating
•⁠  ⁠*Best-rated areas:* Lavelle Road (4.08), Koramangala 5th Block (3.93), Church Street (3.89)

## 4. Recommendations
1.⁠ ⁠For a premium restaurant, offer table booking and aim for a Luxury or Premium price point
2.⁠ ⁠Consider a niche cuisine (Desserts, Cafe, Continental) instead of crowded North or South Indian in busy areas
3.⁠ ⁠Choose a neighbourhood like Indiranagar, which has demand and good ratings

## 5. Limitations
•⁠  ⁠Table booking and higher ratings are linked, but this does not prove booking causes better ratings. Expensive restaurants are more likely to offer booking.
•⁠  ⁠About 3,000 restaurants have no rating, so rating results use only 9,410 restaurants.
•⁠  ⁠The data is a snapshot from one scrape and has no sales, cost or footfall numbers.

## 6. Files
•⁠  ⁠02_clean_data.py: cleaning script
•⁠  ⁠03_load_sqlite.py: loads clean data into SQLite
•⁠  ⁠04_analysis.sql: 6 business questions
•⁠  ⁠data/zomato_clean.csv: cleaned data
•⁠  ⁠Dashboard: Tableau Public link to be added
