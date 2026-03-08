import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

# ডেটা লোড করো
df = pd.read_csv('netflix_titles.csv')

# === Data Cleaning ===
df['director'].fillna('Unknown', inplace=True)
df['cast'].fillna('Unknown', inplace=True)
df['country'].fillna('Unknown', inplace=True)
df['date_added'] = df['date_added'].str.strip()

# === SQL Analysis ===
conn = sqlite3.connect(':memory:')
df.to_sql('netflix', conn, index=False, if_exists='replace')

print("=== ১. Movies vs TV Shows ===")
query1 = pd.read_sql_query("""
    SELECT type, COUNT(*) AS total
    FROM netflix
    GROUP BY type
""", conn)
print(query1)

print("\n=== ২. Top 10 Countries ===")
query2 = pd.read_sql_query("""
    SELECT country, COUNT(*) AS total
    FROM netflix
    WHERE country != 'Unknown'
    GROUP BY country
    ORDER BY total DESC
    LIMIT 10
""", conn)
print(query2)

print("\n=== ৩. Top 10 Directors ===")
query3 = pd.read_sql_query("""
    SELECT director, COUNT(*) AS total
    FROM netflix
    WHERE director != 'Unknown'
    GROUP BY director
    ORDER BY total DESC
    LIMIT 10
""", conn)
print(query3)

print("\n=== ৪. Content Per Year ===")
query4 = pd.read_sql_query("""
    SELECT release_year, COUNT(*) AS total
    FROM netflix
    GROUP BY release_year
    ORDER BY release_year DESC
    LIMIT 10
""", conn)
print(query4)

print("\n=== ৫. Top Ratings ===")
query5 = pd.read_sql_query("""
    SELECT rating, COUNT(*) AS total
    FROM netflix
    WHERE rating IS NOT NULL
    GROUP BY rating
    ORDER BY total DESC
    LIMIT 10
""", conn)
print(query5)

# === Visualizations ===

# Chart 1: Movies vs TV Shows
plt.figure(figsize=(6,4))
sns.barplot(data=query1, x='type', y='total', palette='Reds')
plt.title('Movies vs TV Shows on Netflix')
plt.savefig('chart1_type.png')
plt.close()
print("\n✅ chart1_type.png saved!")

# Chart 2: Top 10 Countries
plt.figure(figsize=(10,5))
sns.barplot(data=query2, x='total', y='country', palette='Blues_r')
plt.title('Top 10 Countries on Netflix')
plt.savefig('chart2_countries.png')
plt.close()
print("✅ chart2_countries.png saved!")

# Chart 3: Content Per Year
plt.figure(figsize=(10,5))
sns.barplot(data=query4, x='release_year', y='total', palette='Greens_r')
plt.title('Netflix Content Per Year')
plt.xticks(rotation=45)
plt.savefig('chart3_years.png')
plt.close()
print("✅ chart3_years.png saved!")

# Chart 4: Top Ratings
plt.figure(figsize=(8,4))
sns.barplot(data=query5, x='rating', y='total', palette='Purples_r')
plt.title('Netflix Content by Rating')
plt.savefig('chart4_ratings.png')
plt.close()
print("✅ chart4_ratings.png saved!")

print("\n🎉 Analysis Complete!")