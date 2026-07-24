# AI Product Success Prediction System 🚀

A Machine Learning based web application that predicts whether a product will become successful or not based on business and customer-related factors.

The system analyzes features like price, marketing budget, customer ratings, competition, brand popularity, and social media performance to predict product success.

---

## Project Overview

This project implements a complete Machine Learning pipeline:

- Dataset Creation
- Data Preprocessing
- Exploratory Data Analysis
- Model Training
- Model Evaluation
- Model Comparison
- Model Deployment

The final model is deployed as an interactive Streamlit web application.

---

## Features

- Predict product success using Machine Learning
- Interactive Streamlit interface
- Real-time predictions
- Data preprocessing and feature scaling
- Multiple machine learning model comparison

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Pickle

---

## Machine Learning Models Used

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- K-Nearest Neighbors (KNN)

---

## Dataset Features

| Feature | Description |
|---|---|
| Price | Product selling price |
| Marketing Budget | Marketing investment |
| Customer Rating | Average customer rating |
| Competitors | Number of competitors |
| Season | Product launch season |
| Category | Product category |
| Brand Popularity | Brand reputation score |
| Social Media Score | Social media engagement |
| Launch Month | Product launch month |
| Customer Reviews | Number of reviews |
| Discount Percentage | Discount offered |

---

## Machine Learning Workflow

```
Dataset Creation
        ↓
Data Preprocessing
        ↓
Exploratory Data Analysis
        ↓
Feature Encoding
        ↓
Feature Scaling
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Model Comparison
        ↓
Best Model Selection
        ↓
Streamlit Deployment
```

---

## Model Evaluation

The models were evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1 Score

The best performing model was selected for deployment.

---

## Deployment

The application is deployed using Streamlit.

Users can enter product details and get predictions:

✅ Product Will Be Successful

❌ Product May Fail

---

## Project Structure

```
AI_Product_Success_Prediction/

│
├── app.py
├── model.pkl
├── scaler.pkl
├── product_success_dataset.csv
├── Logistic_Regression.ipynb
├── Decision_Tree.ipynb
├── Random_Forest.ipynb
├── KNN.ipynb
├── Model_Comparison.ipynb
└── README.md
```

---

## How to Run Locally

Clone the repository:

```bash
git clone <your-repository-link>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## Future Improvements

- Add more real-world datasets
- Improve model performance
- Add prediction probability
- Add analytics dashboard
- Add advanced AI features

---

## Author

**Arshpreet Singh**
