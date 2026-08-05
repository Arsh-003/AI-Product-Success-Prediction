from pathlib import Path

import numpy as np
import pickle
import streamlit as st
from PIL import Image


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="AI Product Success Predictor",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# FILE PATHS
# ---------------------------------------------------------

BASE_DIRECTORY = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIRECTORY / "model.pkl"
SCALER_PATH = BASE_DIRECTORY / "scaler.pkl"


# ---------------------------------------------------------
# LOAD MODEL AND SCALER 
# ---------------------------------------------------------

@st.cache_resource
def load_saved_files():
    """Load the trained model and scaler only once."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "model.pkl was not found in the project folder."
        )

    if not SCALER_PATH.exists():
        raise FileNotFoundError(
            "scaler.pkl was not found in the project folder."
        )

    with MODEL_PATH.open("rb") as model_file:
        trained_model = pickle.load(model_file)

    with SCALER_PATH.open("rb") as scaler_file:
        trained_scaler = pickle.load(scaler_file)

    return trained_model, trained_scaler


try:
    model, scaler = load_saved_files()

except (FileNotFoundError, EOFError, pickle.UnpicklingError) as error:
    st.error(f"Unable to load project files: {error}")
    st.stop()


# ---------------------------------------------------------
# CATEGORY ENCODING
# ---------------------------------------------------------

SEASON_MAP = {
    "Autumn": 0,
    "Spring": 1,
    "Summer": 2,
    "Winter": 3,
}

CATEGORY_MAP = {
    "Beauty": 0,
    "Electronics": 1,
    "Fashion": 2,
    "Home": 3,
    "Sports": 4,
}


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>
        .main {
            background:
                radial-gradient(
                    circle at top left,
                    rgba(99, 102, 241, 0.13),
                    transparent 32%
                ),
                radial-gradient(
                    circle at top right,
                    rgba(16, 185, 129, 0.10),
                    transparent 30%
                );
        }

        .block-container {
            max-width: 1250px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }

        .hero-card {
            padding: 2rem;
            border: 1px solid rgba(128, 128, 128, 0.20);
            border-radius: 24px;
            background: rgba(128, 128, 128, 0.06);
            margin-bottom: 1.5rem;
        }

        .hero-title {
            font-size: 2.7rem;
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 0.6rem;
        }

        .hero-subtitle {
            font-size: 1.05rem;
            opacity: 0.78;
            max-width: 780px;
        }

        .result-card {
            padding: 1.5rem;
            border: 1px solid rgba(128, 128, 128, 0.20);
            border-radius: 22px;
            background: rgba(128, 128, 128, 0.06);
            margin-top: 1rem;
        }

        div[data-testid="stMetric"] {
            border: 1px solid rgba(128, 128, 128, 0.20);
            border-radius: 18px;
            padding: 1rem;
            background: rgba(128, 128, 128, 0.05);
        }

        div.stButton > button {
            width: 100%;
            min-height: 3.2rem;
            border-radius: 14px;
            font-size: 1.05rem;
            font-weight: 700;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:
    st.title("🚀 Product AI")

    st.write(
        "Estimate whether a product is likely to succeed "
        "using business, customer and market-related factors."
    )

    st.divider()

    st.subheader("Model information")
    st.write("Selected model: **Logistic Regression**")
    st.write("Input features: **11**")
    st.write("Output classes: **Success / Failure**")

    st.divider()

    st.caption(
        "The uploaded image is displayed in the report, "
        "but it is not currently analysed by the ML model."
    )


# ---------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------
hero_html = """
<div class="hero-card">
    <div class="hero-title">
        AI Product Success Prediction Dashboard
    </div>
    <div class="hero-subtitle">
        Analyse product positioning, marketing strength,
        customer response and market competition to estimate
        the probability of product success.
    </div>
</div>
"""

st.markdown(
    hero_html,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# PRODUCT IDENTITY
# ---------------------------------------------------------

st.subheader("1. Product identity")

identity_column, image_column = st.columns(
    [1.2, 1],
    gap="large",
)

with identity_column:
    product_name = st.text_input(
        "Product name",
        placeholder="Example: Nova Smartwatch X1",
    )

    company_name = st.text_input(
        "Company or brand name",
        placeholder="Example: Nova Technologies",
    )

    product_description = st.text_area(
        "Short product description",
        placeholder=(
            "Briefly describe the product, target customer "
            "and main value proposition."
        ),
        height=130,
    )

with image_column:
    uploaded_image = st.file_uploader(
        "Upload product image",
        type=["png", "jpg", "jpeg", "webp"],
        help="The image is used for presentation only.",
    )

    if uploaded_image is not None:
        try:
            product_image = Image.open(uploaded_image)

            st.image(
                product_image,
                caption="Uploaded product preview",
                use_container_width=True,
            )

        except Exception:
            st.warning(
                "The uploaded file could not be displayed as an image."
            )

    else:
        st.info(
            "Upload a clear product image to improve the "
            "visual quality of your analysis report."
        )


# ---------------------------------------------------------
# PRODUCT INPUT FORM
# ---------------------------------------------------------

st.subheader("2. Product and market information")

with st.form("product_prediction_form"):
    left_column, middle_column, right_column = st.columns(
        3,
        gap="large",
    )

    with left_column:
        st.markdown("#### Product fundamentals")

        price = st.number_input(
            "Price",
            min_value=10,
            max_value=1000,
            value=450,
            step=10,
        )

        customer_rating = st.slider(
            "Expected customer rating",
            min_value=1.0,
            max_value=5.0,
            value=4.0,
            step=0.1,
        )

        category = st.selectbox(
            "Product category",
            options=[
                "Beauty",
                "Electronics",
                "Fashion",
                "Home",
                "Sports",
            ],
        )

        discount_percentage = st.slider(
            "Discount percentage",
            min_value=0,
            max_value=59,
            value=15,
        )

    with middle_column:
        st.markdown("#### Marketing and brand")

        marketing_budget = st.number_input(
            "Marketing budget",
            min_value=500,
            max_value=50000,
            value=20000,
            step=500,
        )

        brand_popularity = st.slider(
            "Brand popularity score",
            min_value=1,
            max_value=100,
            value=60,
        )

        social_media_score = st.slider(
            "Social media score",
            min_value=1,
            max_value=100,
            value=65,
        )

        customer_reviews = st.number_input(
            "Expected customer reviews",
            min_value=50,
            max_value=9999,
            value=2500,
            step=50,
        )

    with right_column:
        st.markdown("#### Market conditions")

        competitors = st.slider(
            "Number of competitors",
            min_value=1,
            max_value=14,
            value=5,
        )

        season = st.selectbox(
            "Launch season",
            options=[
                "Spring",
                "Summer",
                "Autumn",
                "Winter",
            ],
        )

        launch_month = st.slider(
            "Launch month",
            min_value=1,
            max_value=12,
            value=6,
        )

        st.info(
            "Use realistic values. Extremely optimistic values "
            "can produce an unrealistic success estimate."
        )

    predict_button = st.form_submit_button(
        "Analyse Product Success",
        type="primary",
        use_container_width=True,
    )


# ---------------------------------------------------------
# PREDICTION
# ---------------------------------------------------------

if predict_button:
    encoded_season = SEASON_MAP[season]
    encoded_category = CATEGORY_MAP[category]

    input_data = np.array(
        [
            [
                price,
                marketing_budget,
                customer_rating,
                competitors,
                encoded_season,
                encoded_category,
                brand_popularity,
                social_media_score,
                launch_month,
                customer_reviews,
                discount_percentage,
            ]
        ],
        dtype=float,
    )

    scaled_input = scaler.transform(input_data)

    prediction = int(model.predict(scaled_input)[0])

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(scaled_input)[0]

        failure_probability = float(probabilities[0])
        success_probability = float(probabilities[1])

    else:
        success_probability = float(prediction)
        failure_probability = 1.0 - success_probability

    confidence = max(
        success_probability,
        failure_probability,
    )

    if success_probability >= 0.75:
        risk_level = "Low risk"

    elif success_probability >= 0.50:
        risk_level = "Moderate risk"

    else:
        risk_level = "High risk"

    st.subheader("3. AI prediction report")

    result_column, metrics_column = st.columns(
        [1.15, 1],
        gap="large",
    )

    with result_column:
        display_name = (
            product_name.strip()
            if product_name.strip()
            else "Your product"
        )

        st.markdown(
            '<div class="result-card">',
            unsafe_allow_html=True,
        )

        if prediction == 1:
            st.success(
                f"✅ {display_name} is predicted to succeed."
            )

        else:
            st.error(
                f"⚠️ {display_name} may face a high risk of failure."
            )

        st.write(
            f"Based on the submitted business factors, "
            f"the estimated success probability is "
            f"**{success_probability:.1%}**."
        )

        st.progress(success_probability)

        st.markdown(
            "</div>",
            unsafe_allow_html=True,
        )

    with metrics_column:
        first_metric, second_metric = st.columns(2)

        with first_metric:
            st.metric(
                "Success probability",
                f"{success_probability:.1%}",
            )

            st.metric(
                "Model confidence",
                f"{confidence:.1%}",
            )

        with second_metric:
            st.metric(
                "Failure probability",
                f"{failure_probability:.1%}",
            )

            st.metric(
                "Risk level",
                risk_level,
            )

    with st.expander("View submitted product data"):
        submitted_data = {
            "Product": product_name or "Not provided",
            "Company": company_name or "Not provided",
            "Price": price,
            "Marketing budget": marketing_budget,
            "Customer rating": customer_rating,
            "Competitors": competitors,
            "Season": season,
            "Category": category,
            "Brand popularity": brand_popularity,
            "Social media score": social_media_score,
            "Launch month": launch_month,
            "Customer reviews": customer_reviews,
            "Discount percentage": discount_percentage,
        }

        st.json(submitted_data)

    st.caption(
        "This prediction is based on a synthetic dataset and "
        "should be treated as an educational business estimate, "
        "not guaranteed commercial advice."
    )