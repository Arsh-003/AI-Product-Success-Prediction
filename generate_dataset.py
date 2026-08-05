import pandas as pd
import numpy as np


# Keep the generated dataset the same every time the script runs.
np.random.seed(42)


# Total number of product records to generate.
n = 20000


# -------------------------------------------------------
# GENERATE PRODUCT FEATURES
# -------------------------------------------------------

price = np.random.randint(
    10,
    1000,
    n
)

marketing_budget = np.random.randint(
    500,
    50000,
    n
)

rating = np.round(
    np.random.uniform(
        1,
        5,
        n
    ),
    1
)

competitors = np.random.randint(
    1,
    15,
    n
)

season = np.random.choice(
    [
        "Spring",
        "Summer",
        "Autumn",
        "Winter"
    ],
    n
)

category = np.random.choice(
    [
        "Electronics",
        "Fashion",
        "Home",
        "Sports",
        "Beauty"
    ],
    n
)

brand_popularity = np.random.randint(
    1,
    101,
    n
)

social_media_score = np.random.randint(
    1,
    101,
    n
)

launch_month = np.random.randint(
    1,
    13,
    n
)

customer_reviews = np.random.randint(
    50,
    10000,
    n
)

discount = np.random.randint(
    0,
    60,
    n
)


# -------------------------------------------------------
# NORMALISE IMPORTANT FEATURES
# -------------------------------------------------------

rating_score = (
    rating - 1
) / 4

marketing_score = (
    marketing_budget / 50000
)

brand_score = (
    brand_popularity / 100
)

social_score = (
    social_media_score / 100
)

review_score = (
    customer_reviews / 10000
)

competition_score = (
    1 - competitors / 15
)

discount_score = (
    1 - np.abs(discount - 20) / 40
)

price_score = (
    1 - (price - 10) / 990
)


# Keep every score between 0 and 1.
rating_score = np.clip(
    rating_score,
    0,
    1
)

marketing_score = np.clip(
    marketing_score,
    0,
    1
)

brand_score = np.clip(
    brand_score,
    0,
    1
)

social_score = np.clip(
    social_score,
    0,
    1
)

review_score = np.clip(
    review_score,
    0,
    1
)

competition_score = np.clip(
    competition_score,
    0,
    1
)

discount_score = np.clip(
    discount_score,
    0,
    1
)

price_score = np.clip(
    price_score,
    0,
    1
)


# -------------------------------------------------------
# CATEGORY AND SEASON EFFECTS
# -------------------------------------------------------

category_effect = np.select(
    [
        category == "Electronics",
        category == "Fashion",
        category == "Beauty",
        category == "Home",
        category == "Sports"
    ],
    [
        0.04,
        0.02,
        0.01,
        -0.01,
        0.00
    ],
    default=0.0
)

season_effect = np.select(
    [
        season == "Winter",
        season == "Summer",
        season == "Spring",
        season == "Autumn"
    ],
    [
        0.03,
        0.02,
        0.00,
        -0.01
    ],
    default=0.0
)


# -------------------------------------------------------
# CALCULATE SUCCESS PROBABILITY
# -------------------------------------------------------

success_probability = (
    0.20
    + rating_score * 0.15
    + marketing_score * 0.12
    + brand_score * 0.12
    + social_score * 0.10
    + review_score * 0.08
    + competition_score * 0.08
    + discount_score * 0.05
    + price_score * 0.04
    + category_effect
    + season_effect
)


# Add uncertainty to imitate real-world market behaviour.
market_noise = np.random.normal(
    loc=0,
    scale=0.14,
    size=n
)

success_probability = (
    success_probability
    + market_noise
)


# Prevent probabilities from becoming exactly 0 or 1.
success_probability = np.clip(
    success_probability,
    0.05,
    0.95
)


# Randomly generate the final success label.
success = np.random.binomial(
    n=1,
    p=success_probability
)


# -------------------------------------------------------
# CREATE DATAFRAME
# -------------------------------------------------------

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


# -------------------------------------------------------
# SAVE DATASET
# -------------------------------------------------------

df.to_csv(
    "product_success_dataset.csv",
    index=False
)


# -------------------------------------------------------
# DISPLAY DATASET SUMMARY
# -------------------------------------------------------

print(df.head())

print(
    "\nDataset Shape:",
    df.shape
)

print(
    "\nTarget Distribution:"
)

print(
    df["Product_Success"].value_counts()
)

print(
    "\nTarget Distribution Percentage:"
)

print(
    df["Product_Success"]
    .value_counts(
        normalize=True
    )
    .mul(100)
    .round(2)
)

print(
    "\nDataset saved as "
    "product_success_dataset.csv"
)