import pandas as pd
import numpy as np

np.random.seed(42)

n = 5000

price = np.random.randint(10, 1000, n)
marketing_budget = np.random.randint(500, 50000, n)
rating = np.round(np.random.uniform(1, 5, n), 1)
competitors = np.random.randint(1, 15, n)
season = np.random.choice(
    ["Spring", "Summer", "Autumn", "Winter"], n
)
category = np.random.choice(
    ["Electronics", "Fashion", "Home", "Sports", "Beauty"], n
)
brand_popularity = np.random.randint(1, 101, n)
social_media_score = np.random.randint(1, 101, n)
launch_month = np.random.randint(1, 13, n)
customer_reviews = np.random.randint(50, 10000, n)
discount = np.random.randint(0, 60, n)

score = (
    brand_popularity * 0.30
    + social_media_score * 0.25
    + rating * 15
    + marketing_budget / 2500
    + customer_reviews / 250
    - competitors * 3
    - price / 80
    + discount * 0.4
)

success = np.where(score > np.median(score), 1, 0)

df = pd.DataFrame({
    "Price": price,
    "Marketing_Budget": marketing_budget,
    "Customer_Rating": rating,
    "Competitors": competitors,
    "Season": season,
    "Category": category,
    "Brand_Popularity": brand_popularity,
    "Social_Media_Score": social_media_score,
    "Launch_Month": launch_month,
    "Customer_Reviews": customer_reviews,
    "Discount_Percentage": discount,
    "Product_Success": success
})

df.to_csv("product_success_dataset.csv", index=False)

print(df.head())
print("\nDataset Shape:", df.shape)
print("\nDataset saved as product_success_dataset.csv")
