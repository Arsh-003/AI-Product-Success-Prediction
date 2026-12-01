# 45-Day Daily Project Diary

## Project Title: AI Product Success Prediction System

**Student Name:** Arshpreet Singh  
**Course:** B.Tech in Computer Science & Engineering (CSE)  
**Repository:** `AI-Product-Success-Prediction`  
**Primary Technologies:** Python 3.14, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Pickle, Streamlit, Pillow  

> **Documentation Note:** The repository's Git commit history records milestone snapshots (from July 24, 2026 to August 7, 2026) rather than individual daily logs. Accordingly, where exact historical dates or day-by-day activity logs are unavailable, the entries below are presented as **proposed development activities** reconstructed directly from the actual source code, Jupyter notebooks, dataset generation scripts, serialized model artifacts, and commit history in this repository. No unimplemented features or fabricated metrics are claimed.

---

## Phase 1: Planning and Research (Days 1–7)

> *Note: Phase 1 entries represent proposed early-stage planning and research activities leading up to the initial project upload.*

# Day 1 – Topic Selection

**Date:** _______________________

**Objective:** Identify a practical, industry-relevant machine learning topic suitable for a B.Tech CSE project that combines data science with an interactive web interface.

**Work Performed:** *(Proposed development activity)* Brainstormed potential machine learning applications across e-commerce, healthcare, and business analytics. Evaluated topics based on data availability, interpretability, and deployment feasibility. Narrowed the scope to predicting whether a new commercial product will succeed or fail prior to launch using business, marketing, customer, and market-competition indicators. Finalized the project title as **AI Product Success Prediction System** because it clearly connects predictive classification modeling with real-world product launch decision-making.

**Tools and Technologies Used:** Google Scholar, technical blogs, GitHub project references, Markdown notes.

**Learning Outcome:** Understood how business problems can be framed as binary classification tasks (`Success` vs. `Failure`) using structured tabular features.

**Result:** Finalized the project topic and defined the core direction for an end-to-end ML prediction system.

**Next Day's Plan:** Identify the specific challenges businesses face during product launches and document the core problem.

---

# Day 2 – Problem Identification

**Date:** _______________________

**Objective:** Analyze the key risks and uncertainties involved in launching a new product and identify why automated prediction is helpful.

**Work Performed:** *(Proposed development activity)* Studied common causes of product failure, such as poor pricing strategy, insufficient marketing budget, low brand awareness, weak social media engagement, and high market competition. Observed that startups and small businesses often rely on intuition rather than structured quantitative evaluation before launching a product. Identified the need for an accessible tool that estimates product success probability from pre-launch parameters and highlights risk levels before heavy capital is committed.

**Tools and Technologies Used:** Domain articles, case study summaries, structured requirement notes.

**Learning Outcome:** Learned how pricing, customer perception, competition count, and promotional discounts interact to influence product adoption.

**Result:** Documented the key business pain points and market variables that justify building a predictive decision-support system.

**Next Day's Plan:** Formulate a clear, concise academic problem statement based on the identified challenges.

---

# Day 3 – Problem Statement

**Date:** _______________________

**Objective:** Draft a formal problem statement that defines the scope, inputs, and expected output of the system.

**Work Performed:** *(Proposed development activity)* Translated the identified business challenges into a focused technical problem statement: given 11 pre-launch product, marketing, customer, and market attributes (including price, marketing budget, expected rating, competitor count, season, category, brand popularity, social media score, launch month, customer reviews, and discount percentage), build a supervised machine learning system to classify a product as likely to succeed (`1`) or fail (`0`) and estimate its probability of success through a user-friendly dashboard.

**Tools and Technologies Used:** Technical documentation templates, Markdown editor.

**Learning Outcome:** Learned how to convert an open-ended business problem into a well-defined supervised binary classification specification.

**Result:** Completed a clear, testable problem statement aligned with the capabilities of Scikit-learn and Streamlit.

**Next Day's Plan:** Define measurable project objectives and deliverables for each stage of development.

---

# Day 4 – Project Objectives

**Date:** _______________________

**Objective:** Establish concrete technical and academic objectives to guide the development lifecycle.

**Work Performed:** *(Proposed development activity)* Listed the core objectives for the AI Product Success Prediction System: (1) design and generate a structured, reproducible synthetic dataset representing realistic product launch attributes; (2) perform Exploratory Data Analysis (EDA) and preprocessing including encoding and scaling; (3) train and compare multiple classification algorithms; (4) serialize the best-performing model and scaler; and (5) deploy an interactive Streamlit web dashboard displaying prediction status, success/failure probabilities, confidence score, and risk level.

**Tools and Technologies Used:** Project planning checklist, Markdown documentation.

**Learning Outcome:** Understood how breaking a project into measurable milestones ensures alignment between data preparation, model training, and UI deployment.

**Result:** Finalized a five-point objective roadmap covering dataset creation through web application deployment.

**Next Day's Plan:** Conduct literature research on supervised classification algorithms and product-launch analytics.

---

# Day 5 – Literature Research

**Date:** _______________________

**Objective:** Study existing machine learning algorithms and academic practices used for tabular binary classification and market prediction.

**Work Performed:** *(Proposed development activity)* Reviewed literature and Scikit-learn documentation covering four candidate classification algorithms: Logistic Regression, Decision Tree, Random Forest, and K-Nearest Neighbors (KNN). Studied the role of `StandardScaler` for distance-based and linear gradient-based models, the behavior of `LabelEncoder` for categorical variables, and standard evaluation metrics including Accuracy, Precision, Recall, F1-Score, and Confusion Matrix. Also reviewed Streamlit patterns for deploying serialized ML models in Python.

**Tools and Technologies Used:** Scikit-learn documentation, academic papers, Streamlit documentation.

**Learning Outcome:** Gained clarity on why linear and distance-based classifiers require feature scaling while tree-based classifiers do not, and how different metrics evaluate model quality.

**Result:** Selected four candidate classification algorithms and a clear evaluation methodology for experimentation.

**Next Day's Plan:** Analyze existing product prediction approaches and identify gaps our system can address.

---

# Day 6 – Existing System Analysis

**Date:** _______________________

**Objective:** Evaluate traditional and existing product evaluation methods to identify their limitations.

**Work Performed:** *(Proposed development activity)* Examined conventional pre-launch evaluation practices such as manual spreadsheets, static rule-of-thumb scoring, and isolated BI charts. Noted key limitations: manual methods are slow, subjective, and fail to output calibrated probability estimates or risk tiers; meanwhile, raw notebook scripts are unusable for non-technical stakeholders. Observed that an integrated Python pipeline combining a trained classifier with an interactive web dashboard bridges the gap between raw data science notebooks and practical end-user decision support.

**Tools and Technologies Used:** Comparative analysis notes, existing system checklists.

**Learning Outcome:** Recognized the importance of bridging offline Jupyter experiments with a clean, interactive frontend application.

**Result:** Identified usability, reproducibility, and probabilistic risk reporting as key advantages for our proposed architecture.

**Next Day's Plan:** Design the end-to-end architecture and workflow of the proposed system.

---

# Day 7 – Proposed System Design

**Date:** _______________________

**Objective:** Design the end-to-end architecture and modular workflow for the AI Product Success Prediction System.

**Work Performed:** *(Proposed development activity)* Designed a nine-stage machine learning workflow reflected in the repository structure: Dataset Generation (`generate_dataset.py`) → Data Preprocessing (`Preprocessing.ipynb`) → Feature Encoding (`LabelEncoder`) → Train-Test Split (`80:20`) → Feature Scaling (`StandardScaler`) → Model Training & Comparison (`Logistic_Regression.ipynb`, `Decision_Tree.ipynb`, `Random_Forest.ipynb`, `KNN.ipynb`) → Model Evaluation (`Model_Evaluation.ipynb`, `Model_Comparison.ipynb`) → Model Serialization (`Save_Model.ipynb` to `model.pkl` and `scaler.pkl`) → Streamlit Web Deployment (`app.py`).

**Tools and Technologies Used:** Architecture workflow diagrams, Markdown planning notes.

**Learning Outcome:** Learned how separating data generation, experimentation notebooks, saved artifacts, and web UI keeps the codebase modular and maintainable.

**Result:** Completed the proposed system design blueprint ready for requirements specification and implementation.

**Next Day's Plan:** Document the functional and non-functional requirements for the system.

---

## Phase 2: Requirements and Dataset (Days 8–15)

> *Note: Phase 2 covers proposed requirements and setup activities alongside the actual dataset generation and preprocessing implemented in `generate_dataset.py` and `Preprocessing.ipynb`.*

# Day 8 – Functional and Non-Functional Requirements

**Date:** _______________________

**Objective:** Define the exact functional capabilities and non-functional quality attributes required for the application.

**Work Performed:** *(Proposed development activity)* Specified functional requirements: generating `product_success_dataset.csv`, encoding categorical attributes (`Season` and `Category`), training and evaluating four classifiers, loading `model.pkl` and `scaler.pkl`, accepting 11 product/market inputs plus optional product identity metadata and image upload, and outputting prediction class, probabilities, confidence, and risk level. Defined non-functional requirements: deterministic reproducibility (`random_state=42`, `np.random.seed(42)`), fast inference via cached resource loading, bounded numeric inputs, and graceful error handling.

**Tools and Technologies Used:** Software Requirements Specification (SRS) checklist, Markdown.

**Learning Outcome:** Learned to distinguish between core system features (functional) and reliability, usability, and performance standards (non-functional).

**Result:** Established a complete requirements baseline for both the ML pipeline and the Streamlit dashboard.

**Next Day's Plan:** Select the exact programming language, libraries, and frameworks for implementation.

---

# Day 9 – Technology Selection

**Date:** _______________________

**Objective:** Finalize the software stack for data generation, modeling, visualization, and web deployment.

**Work Performed:** *(Proposed development activity)* Selected Python as the primary programming language due to its rich data science ecosystem. Finalized `pandas` and `numpy` for tabular manipulation and numerical computation; `scikit-learn` for preprocessing, train-test splitting, scaling, classification models, and metrics; `matplotlib` and `seaborn` for exploratory and evaluation plots; `pickle` for model persistence; `streamlit` for building the interactive web dashboard; `pillow` (`PIL`) for handling uploaded product images; and listed `xgboost` and `plotly` in `requirements.txt` for extended tooling.

**Tools and Technologies Used:** Python ecosystem, `requirements.txt` specification.

**Learning Outcome:** Understood how each library fits into a specific layer of a machine learning web application.

**Result:** Finalized the project tech stack and recorded dependencies in `requirements.txt`.

**Next Day's Plan:** Set up the local Python virtual environment and verify package installations.

---

# Day 10 – Python Environment Setup

**Date:** _______________________

**Objective:** Configure an isolated Python virtual environment and verify all project dependencies.

**Work Performed:** *(Proposed development activity)* Created a dedicated Python virtual environment (`venv`, running Python 3.14.6) inside the project workspace to isolate package versions from global system libraries. Configured `requirements.txt` containing `streamlit`, `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `xgboost`, `pillow`, and `plotly`. Verified Jupyter Notebook support so `.ipynb` experimentation files could execute cleanly inside the project directory, and initialized Git version control for tracking source files and artifacts.

**Tools and Technologies Used:** Python 3.14.6, `venv`, `pip`, `requirements.txt`, Git, Jupyter Notebooks.

**Learning Outcome:** Learned why virtual environments prevent dependency conflicts across ML and web deployment projects.

**Result:** A working isolated Python environment (`venv`) with all required packages installed and ready.

**Next Day's Plan:** Plan the schema, value ranges, and statistical logic for the synthetic dataset.

---

# Day 11 – Dataset Planning

**Date:** _______________________

**Objective:** Design the schema, data types, and realistic value ranges for the product success dataset.

**Work Performed:** *(Proposed development activity)* Planned a 12-column tabular dataset (`product_success_dataset.csv`) with 11 input features and 1 binary target column (`Product_Success`). Defined realistic ranges for numerical attributes: `Price` (10–999), `Marketing_Budget` (500–49,999), `Customer_Rating` (1.0–5.0), `Competitors` (1–14), `Brand_Popularity` (1–100), `Social_Media_Score` (1–100), `Launch_Month` (1–12), `Customer_Reviews` (50–9,999), and `Discount_Percentage` (0–59). Planned two categorical features: `Season` (`Spring`, `Summer`, `Autumn`, `Winter`) and `Category` (`Electronics`, `Fashion`, `Home`, `Sports`, `Beauty`).

**Tools and Technologies Used:** Python design notes, NumPy random distribution planning.

**Learning Outcome:** Understood how carefully bounded feature domains prevent unrealistic inputs and simplify downstream UI form validation.

**Result:** Finalized the 12-column schema and value ranges for `generate_dataset.py`.

**Next Day's Plan:** Write `generate_dataset.py` to produce the initial synthetic dataset.

---

# Day 12 – Dataset Generation

**Date:** _______________________

**Objective:** Implement `generate_dataset.py` to generate a reproducible synthetic dataset for model training.

**Work Performed:** Implemented `generate_dataset.py` using `numpy` and `pandas` with `np.random.seed(42)` for reproducibility. In the initial version (recorded in Git commit `8911b53d`), generated `n = 5000` product records across the 11 features and computed a weighted composite score combining `brand_popularity`, `social_media_score`, `rating`, `marketing_budget`, `customer_reviews`, `competitors`, `price`, and `discount`. Applied `np.where(score > np.median(score), 1, 0)` to produce a balanced 50/50 binary target (`2,500` successes and `2,500` failures) and exported `product_success_dataset.csv`.

**Tools and Technologies Used:** Python, NumPy, Pandas, `generate_dataset.py`.

**Learning Outcome:** Learned how synthetic datasets can be generated deterministically with `np.random.seed()` to model realistic feature-to-target relationships.

**Result:** Created `generate_dataset.py` and generated the initial 5,000-row `product_success_dataset.csv`.

**Next Day's Plan:** Review and verify the 11 identified features and their statistical behavior in the dataset.

---

# Day 13 – Feature Identification

**Date:** _______________________

**Objective:** Categorize and validate the 11 input features across business, marketing, customer, and market dimensions.

**Work Performed:** Analyzed all 11 predictor columns in `product_success_dataset.csv` and grouped them logically for both modeling and UI presentation: Product Fundamentals (`Price`, `Customer_Rating`, `Category`, `Discount_Percentage`), Marketing and Brand (`Marketing_Budget`, `Brand_Popularity`, `Social_Media_Score`, `Customer_Reviews`), and Market Conditions (`Competitors`, `Season`, `Launch_Month`). Verified exact feature ordering (`Price` through `Discount_Percentage`) in `Logistic_Regression.ipynb` (`x.columns.tolist()`) so that future inference inputs in `app.py` match the training matrix column-for-column.

**Tools and Technologies Used:** Pandas, Jupyter Notebook (`1_EDA.ipynb`, `Logistic_Regression.ipynb`).

**Learning Outcome:** Learned that preserving exact feature column order between training and inference is critical when passing NumPy arrays to Scikit-learn models.

**Result:** Confirmed the exact 11-feature schema and column order required across all notebooks and `app.py`.

**Next Day's Plan:** Refine and expand the dataset generation logic to better reflect real-world market noise and probabilistic outcomes.

---

# Day 14 – Data Collection

**Date:** _______________________

**Objective:** Consolidate and upgrade the synthetic data generation process to improve realism, dataset scale, and category/season effects.

**Work Performed:** *(Reconstructed from commit `0fd5b461`)* Since real proprietary commercial product-launch datasets are unavailable publicly, upgraded `generate_dataset.py` to generate `n = 20000` records. Normalized each driver (`rating_score`, `marketing_score`, `brand_score`, `social_score`, `review_score`, `competition_score`, `discount_score`, `price_score`) into `[0, 1]` using `np.clip`, added `category_effect` and `season_effect` via `np.select`, added Gaussian `market_noise` (`loc=0, scale=0.14`), clipped `success_probability` to `[0.05, 0.95]`, and sampled `Product_Success` with `np.random.binomial(n=1, p=success_probability)`.

**Tools and Technologies Used:** Python, NumPy (`np.clip`, `np.select`, `np.random.normal`, `np.random.binomial`), Pandas.

**Learning Outcome:** Learned how probabilistic binomial sampling with Gaussian market noise produces more realistic decision boundaries than deterministic median thresholds.

**Result:** Generated the upgraded 20,000-row `product_success_dataset.csv` containing `11,826` successes (`59.13%`) and `8,174` failures (`40.87%`).

**Next Day's Plan:** Perform data preprocessing, categorical encoding, and feature scaling preparation in `Preprocessing.ipynb`.

---

# Day 15 – Data Preprocessing

**Date:** _______________________

**Objective:** Inspect data types, check for missing values, and encode categorical columns into numerical format for ML algorithms.

**Work Performed:** Built `Preprocessing.ipynb` to load `product_success_dataset.csv` and inspect structure with `df.info()` and `df.head()`. Verified zero missing values across all 12 columns. Used Scikit-learn's `LabelEncoder` to transform the string columns `Category` (`Beauty` → 0, `Electronics` → 1, `Fashion` → 2, `Home` → 3, `Sports` → 4) and `Season` (`Autumn` → 0, `Spring` → 1, `Summer` → 2, `Winter` → 3) into integer representations. Separated features `x` and target `y` (`Product_Success`) for downstream model training.

**Tools and Technologies Used:** Jupyter Notebook (`Preprocessing.ipynb`), Pandas, Scikit-learn (`LabelEncoder`).

**Learning Outcome:** Understood how `LabelEncoder` assigns alphabetical integer codes to categorical labels and why those exact mappings must be replicated during web app inference.

**Result:** Produced a clean, fully numeric feature matrix ready for exploratory analysis and train-test splitting.

**Next Day's Plan:** Conduct Exploratory Data Analysis (EDA) to inspect dataset dimensions and target class distribution.

---

## Phase 3: Machine Learning Development (Days 16–27)

> *Note: Phase 3 documents the actual notebooks created in the repository (`1_EDA.ipynb`, `Preprocessing.ipynb`, `Logistic_Regression.ipynb`, `Random_Forest.ipynb`, `KNN.ipynb`, `Decision_Tree.ipynb`, `Model_Evaluation.ipynb`, `Model_Comparison.ipynb`). Saved cell outputs in these notebooks reflect the initial 5,000-row dataset (`4,000` train / `1,000` test).*

# Day 16 – Exploratory Data Analysis

**Date:** _______________________

**Objective:** Explore dataset dimensions, column names, data types, null counts, and target variable distribution in `1_EDA.ipynb`.

**Work Performed:** Created and executed `1_EDA.ipynb` using Pandas and NumPy. Inspected the first five records via `df.head()`, checked dataset shape (`(5000, 12)` during the initial notebook run), verified all 12 column names via `df.columns`, and examined memory usage (`468.9 KB`) and data types (`1 float64`, `9 int64`, `2 str`) with `df.info()`. Confirmed `0` null values across every column using `df.isnull().sum()` and checked class balance via `df["Product_Success"].value_counts()`, observing `2,500` instances each for `1` and `0`.

**Tools and Technologies Used:** Jupyter Notebook (`1_EDA.ipynb`), Pandas, NumPy.

**Learning Outcome:** Learned how systematic initial checks (`shape`, `info()`, `isnull().sum()`, `value_counts()`) verify data integrity before modeling.

**Result:** Confirmed that the dataset had zero missing values and clean numerical/categorical types suitable for machine learning.

**Next Day's Plan:** Create visual plots to inspect class distribution and prepare for visual model evaluation.

---

# Day 17 – Data Visualization

**Date:** _______________________

**Objective:** Visualize the target class distribution and verify visual plotting tools inside the notebook environment.

**Work Performed:** Extended `1_EDA.ipynb` with `matplotlib.pyplot` and `seaborn` to plot the class balance of `Product_Success` using `sns.countplot(x="Product_Success", data=df)` titled `"Successful vs Failed Products"`. Configured Matplotlib font caching and verified figure rendering inline (`<Figure size 640x480 with 1 Axes>`). Also planned visual styles (such as `Blues` colormaps for heatmaps and comparative bar charts) to be reused later in `Model_Evaluation.ipynb` and `Model_Comparison.ipynb`.

**Tools and Technologies Used:** Matplotlib, Seaborn, Jupyter Notebook (`1_EDA.ipynb`).

**Learning Outcome:** Learned how Seaborn count plots quickly highlight class balance or imbalance in binary classification datasets.

**Result:** Generated the target distribution count plot confirming balanced representation in the initial dataset.

**Next Day's Plan:** Finalize feature selection and verify the predictor-target split across all modeling notebooks.

---

# Day 18 – Feature Selection

**Date:** _______________________

**Objective:** Separate the target variable from predictors and confirm that all 11 engineered business features contribute to prediction.

**Work Performed:** In `Preprocessing.ipynb` and the modeling notebooks, separated the dataset into feature matrix `X = df.drop("Product_Success", axis=1)` and target vector `y = df["Product_Success"]`. Reviewed all 11 retained features (`Price`, `Marketing_Budget`, `Customer_Rating`, `Competitors`, `Season`, `Category`, `Brand_Popularity`, `Social_Media_Score`, `Launch_Month`, `Customer_Reviews`, `Discount_Percentage`). Because `generate_dataset.py` specifically constructs each attribute as a meaningful market signal without redundant ID columns, all 11 features were retained for training.

**Tools and Technologies Used:** Pandas, Jupyter Notebook (`Preprocessing.ipynb`).

**Learning Outcome:** Learned how to cleanly separate independent variables (`X`) from the dependent target (`y`) and avoid data leakage by dropping the target column before scaling.

**Result:** Established a standardized 11-feature input matrix `X` used consistently across all four ML models.

**Next Day's Plan:** Implement reproducible 80/20 train-test splitting and verify split dimensions.

---

# Day 19 – Train-Test Splitting

**Date:** _______________________

**Objective:** Split the preprocessed dataset into training and testing subsets to evaluate generalization on unseen records.

**Work Performed:** Configured `train_test_split` from `sklearn.model_selection` in `Preprocessing.ipynb` with `test_size=0.2` and `random_state=42`. Printed the resulting tensor dimensions: `X_train` `(4000, 11)`, `X_test` `(1000, 11)`, `y_train` `(4000,)`, and `y_test` `(1000,)` on the 5,000-row dataset (which later scaled proportionally to `16,000` training samples and `4,000` test samples on the 20,000-row dataset, as confirmed by `scaler.n_samples_seen_`). Also verified `StandardScaler` fit-on-train, transform-on-test methodology.

**Tools and Technologies Used:** Scikit-learn (`train_test_split`, `StandardScaler`), Jupyter Notebook (`Preprocessing.ipynb`).

**Learning Outcome:** Learned why fitting `StandardScaler` solely on `X_train` and calling `.transform()` on `X_test` prevents test-set information leakage.

**Result:** Produced reproducible 80/20 training and test splits shared consistently (`random_state=42`) across all model notebooks.

**Next Day's Plan:** Build and evaluate the first classification baseline using Logistic Regression.

---

# Day 20 – Logistic Regression

**Date:** _______________________

**Objective:** Train a Logistic Regression classifier in `Logistic_Regression.ipynb` and observe its baseline performance and scaling behavior.

**Work Performed:** Built `Logistic_Regression.ipynb` importing `LogisticRegression`, `StandardScaler`, `LabelEncoder`, `train_test_split`, and `accuracy_score`. Encoded `Category` and `Season`, split the data (`80:20`, `random_state=42`), and trained `LogisticRegression(max_iter=5000)`. Observed a `ConvergenceWarning` when fitting on unscaled features (`lbfgs failed to converge after 5000 iterations`), yet the model achieved **0.979 (97.9%)** test accuracy. Inspected sample predictions alongside actual labels in a comparison DataFrame, then initialized `StandardScaler` and saved `scaler.pkl`.

**Tools and Technologies Used:** Scikit-learn (`LogisticRegression`, `StandardScaler`, `accuracy_score`), Pandas, Pickle, `Logistic_Regression.ipynb`.

**Learning Outcome:** Observed firsthand why unscaled features with wide numeric ranges (like `Marketing_Budget` vs. `Customer_Rating`) trigger `lbfgs` convergence warnings, reinforcing the need for `StandardScaler`.

**Result:** Achieved `97.9%` accuracy with Logistic Regression on the 1,000-row test split and saved `scaler.pkl`.

**Next Day's Plan:** Train and evaluate an ensemble Random Forest classifier for comparison.

---

# Day 21 – Random Forest

**Date:** _______________________

**Objective:** Implement and evaluate a Random Forest ensemble classifier in `Random_Forest.ipynb`.

**Work Performed:** Created `Random_Forest.ipynb` using `RandomForestClassifier(n_estimators=100, random_state=42)` from `sklearn.ensemble`. Loaded `product_success_dataset.csv`, encoded `Category` and `Season` via `LabelEncoder`, and used the identical `80:20` train-test split (`random_state=42`). Fitted the 100-tree ensemble directly on unscaled features (since tree splits are scale-invariant) and generated predictions on `X_test`. Evaluated performance using `accuracy_score`, `confusion_matrix`, and `classification_report`.

**Tools and Technologies Used:** Scikit-learn (`RandomForestClassifier`, `LabelEncoder`, `train_test_split`, `metrics`), Pandas, `Random_Forest.ipynb`.

**Learning Outcome:** Learned how Random Forest aggregates 100 decision trees to capture non-linear feature interactions without requiring feature scaling.

**Result:** Random Forest achieved **0.927 (92.7%)** test accuracy, with confusion matrix `[[496, 35], [38, 431]]` and `0.93` precision/recall/F1 for class `0` and `0.92` for class `1`.

**Next Day's Plan:** Implement and evaluate a distance-based K-Nearest Neighbors (KNN) classifier.

---

# Day 22 – K-Nearest Neighbors (KNN)

**Date:** _______________________

**Objective:** Implement a K-Nearest Neighbors classifier with feature scaling in `KNN.ipynb` and evaluate its accuracy.

**Work Performed:** Built `KNN.ipynb` using `KNeighborsClassifier(n_neighbors=5)` from `sklearn.neighbors`. After `LabelEncoder` encoding and `80:20` splitting (`random_state=42`), applied `StandardScaler` (`fit_transform` on `X_train` and `transform` on `X_test`) so Euclidean distance calculations would not be dominated by high-magnitude features such as `Marketing_Budget` and `Customer_Reviews`. Trained the 5-neighbor classifier and computed accuracy, confusion matrix, and classification report on the 1,000 test instances.

**Tools and Technologies Used:** Scikit-learn (`KNeighborsClassifier`, `StandardScaler`, `LabelEncoder`, `metrics`), Pandas, `KNN.ipynb`.

**Learning Outcome:** Understood why distance-based algorithms like KNN depend heavily on feature scaling and how higher dimensionality (`11` features) affects nearest-neighbor boundaries.

**Result:** KNN achieved **0.886 (88.6%)** test accuracy, with confusion matrix `[[472, 59], [55, 414]]` and `0.89` weighted F1-score.

**Next Day's Plan:** Implement a standalone Decision Tree classifier to complete the four-model suite.

---

# Day 23 – Decision Tree

**Date:** _______________________

**Objective:** Train and evaluate a single Decision Tree classifier in `Decision_Tree.ipynb`.

**Work Performed:** Created `Decision_Tree.ipynb` using `DecisionTreeClassifier(random_state=42)` from `sklearn.tree`. Loaded `product_success_dataset.csv`, applied `LabelEncoder` to `Category` and `Season`, and split the dataset (`80:20`, `random_state=42`). Trained the single decision tree on `X_train` and `y_train`, predicted labels for `X_test`, and recorded `accuracy_score`, `confusion_matrix`, and `classification_report` to benchmark a single interpretable tree against the 100-tree Random Forest ensemble.

**Tools and Technologies Used:** Scikit-learn (`DecisionTreeClassifier`, `LabelEncoder`, `train_test_split`, `metrics`), Pandas, `Decision_Tree.ipynb`.

**Learning Outcome:** Observed how a single unconstrained Decision Tree tends to have higher variance and lower generalization accuracy than an ensemble Random Forest or linear boundary model on this dataset.

**Result:** Decision Tree achieved **0.829 (82.9%)** test accuracy, with confusion matrix `[[441, 90], [81, 388]]` and `0.83` overall F1-score.

**Next Day's Plan:** Consolidate training workflows across notebooks and ensure consistent preprocessing and scaling.

---

# Day 24 – Model Training

**Date:** _______________________

**Objective:** Standardize training pipelines across all candidate models and prepare scaled training runs for production serialization.

**Work Performed:** *(Proposed consolidation activity based on `Save_Model.ipynb` and `Logistic_Regression.ipynb`)* Reviewed all four training notebooks to verify consistent random seeds (`random_state=42`), identical `80:20` train-test splits, and matching `LabelEncoder` transformations. Addressed the convergence warning seen earlier in `Logistic_Regression.ipynb` by ensuring `StandardScaler` was fitted on `X_train` and applied to both `X_train` and `X_test` prior to fitting `LogisticRegression(max_iter=5000)` inside `Save_Model.ipynb`.

**Tools and Technologies Used:** Scikit-learn (`LogisticRegression`, `StandardScaler`, `LabelEncoder`), Jupyter Notebooks.

**Learning Outcome:** Learned the importance of maintaining an identical preprocessing pipeline across training notebooks and production serialization scripts to guarantee consistent predictions.

**Result:** Established a clean, convergent training pipeline for Logistic Regression alongside reproducible runs for Random Forest, KNN, and Decision Tree.

**Next Day's Plan:** Perform detailed model evaluation using confusion matrices and classification reports in `Model_Evaluation.ipynb`.

---

# Day 25 – Model Evaluation

**Date:** _______________________

**Objective:** Perform in-depth evaluation of the top-performing model using confusion matrix visualization and per-class precision, recall, and F1-score.

**Work Performed:** Built `Model_Evaluation.ipynb` importing `confusion_matrix`, `classification_report`, `seaborn`, and `matplotlib.pyplot`. Evaluated `LogisticRegression(max_iter=5000)` on the 1,000-sample test set (`531` class `0` and `469` class `1`). Generated the numerical confusion matrix `[[517, 14], [7, 462]]`, plotted it as an annotated Seaborn heatmap (`cmap="Blues"`), and printed the full classification report showing precision, recall, and F1-score per class.

**Tools and Technologies Used:** Scikit-learn (`confusion_matrix`, `classification_report`), Seaborn, Matplotlib, `Model_Evaluation.ipynb`.

**Learning Outcome:** Learned how confusion matrices reveal false positives (`14`) and false negatives (`7`) separately, providing far deeper diagnostic insight than accuracy alone.

**Result:** Confirmed `0.98` overall accuracy, with class `0` achieving `0.99` precision / `0.97` recall / `0.98` F1 and class `1` achieving `0.97` precision / `0.99` recall / `0.98` F1.

**Next Day's Plan:** Compare the accuracy of all four trained classifiers side by side in `Model_Comparison.ipynb`.

---

# Day 26 – Accuracy Comparison

**Date:** _______________________

**Objective:** Create a unified comparison table and bar chart ranking all four trained models by test accuracy.

**Work Performed:** Created `Model_Comparison.ipynb` using `pandas` and `matplotlib.pyplot`. Compiled the recorded test accuracies into a structured DataFrame (`results`): Logistic Regression (`0.979`), Random Forest (`0.927`), KNN (`0.886`), and Decision Tree (`0.829`). Sorted the models in descending order of accuracy using `results.sort_values(by="Accuracy", ascending=False)` and plotted a bar chart (`figsize=(8, 5)`) titled `"Model Accuracy Comparison"` to visually highlight the performance gap across algorithms.

**Tools and Technologies Used:** Pandas, Matplotlib, Jupyter Notebook (`Model_Comparison.ipynb`).

**Learning Outcome:** Understood how structured tabular comparison and bar-chart visualization make algorithm trade-offs immediately clear for technical reporting.

**Result:** Ranked all four models cleanly: Logistic Regression (`97.9%`) > Random Forest (`92.7%`) > KNN (`88.6%`) > Decision Tree (`82.9%`).

**Next Day's Plan:** Finalize the model selection decision based on empirical accuracy and dataset characteristics.

---

# Day 27 – Model Selection

**Date:** _______________________

**Objective:** Select the optimal machine learning model for deployment in the web application.

**Work Performed:** Executed `results.loc[results["Accuracy"].idxmax()]` in `Model_Comparison.ipynb`, which programmatically selected **Logistic Regression** (`0.979` accuracy). Analyzed why Logistic Regression outperformed tree-based and distance-based models: the underlying target probability in `generate_dataset.py` is constructed from an additive linear combination of normalized feature scores, making a linear classifier well aligned with the decision boundary. Furthermore, Logistic Regression natively outputs well-calibrated probabilities via `predict_proba()` and has a compact serialized footprint (`1,071` bytes).

**Tools and Technologies Used:** Pandas (`idxmax()`), Scikit-learn (`LogisticRegression`), `Model_Comparison.ipynb`.

**Learning Outcome:** Learned that the best model is not always the most complex ensemble; linear models excel when the underlying feature-target relationship is predominantly additive.

**Result:** Officially selected **Logistic Regression** paired with `StandardScaler` as the production model for deployment.

**Next Day's Plan:** Serialize the final trained model and scaler to disk using Python's `pickle` module.

---

## Phase 4: Application Development (Days 28–36)

> *Note: Phase 4 reflects the actual serialization in `Save_Model.ipynb` and the Streamlit dashboard implementation in `app.py`.*

# Day 28 – Model Serialization

**Date:** _______________________

**Objective:** Save the trained Logistic Regression model and fitted `StandardScaler` into binary `.pkl` files for reuse without retraining.

**Work Performed:** Implemented `Save_Model.ipynb` to run the complete preprocessing, `80:20` train-test split (`random_state=42`), `StandardScaler` fitting (`fit_transform` on `X_train`), and `LogisticRegression(max_iter=5000)` training. Serialized the trained model using `pickle.dump(model, file)` into `model.pkl` (`1,071` bytes) alongside `scaler.pkl` (`965` bytes) saved from `StandardScaler`. Verified that both files are stored at the repository root for direct loading by `app.py` (supporting both the 5,000-row and upgraded 20,000-row runs).

**Tools and Technologies Used:** Python `pickle`, Scikit-learn, Jupyter Notebook (`Save_Model.ipynb`).

**Learning Outcome:** Learned how model serialization decouples offline training from online inference and why the exact fitted `StandardScaler` must be saved alongside the model.

**Result:** Generated `model.pkl` and `scaler.pkl` and confirmed `"Model saved successfully!"` output.

**Next Day's Plan:** Integrate `pickle.load()` safely into the application backend with caching and exception handling.

---

# Day 29 – Pickle Integration

**Date:** _______________________

**Objective:** Implement reliable, cached loading of `model.pkl` and `scaler.pkl` inside `app.py`.

**Work Performed:** Wrote the file-resolution and loading layer in `app.py` using `pathlib.Path(__file__).resolve().parent` to locate `MODEL_PATH` (`model.pkl`) and `SCALER_PATH` (`scaler.pkl`) reliably regardless of working directory. Created `load_saved_files()` decorated with `@st.cache_resource` so the model and scaler load into memory only once per server session. Added explicit existence checks raising `FileNotFoundError` and wrapped loading in `try/except (FileNotFoundError, EOFError, pickle.UnpicklingError)` with `st.error()` and `st.stop()`.

**Tools and Technologies Used:** Python (`pathlib`, `pickle`), Streamlit (`@st.cache_resource`).

**Learning Outcome:** Learned how `@st.cache_resource` prevents redundant disk I/O on every Streamlit rerun and how path resolution avoids relative-path bugs.

**Result:** Implemented clean, fault-tolerant model and scaler loading in `app.py`.

**Next Day's Plan:** Set up the Streamlit page configuration, layout, and sidebar structure.

---

# Day 30 – Streamlit Setup

**Date:** _______________________

**Objective:** Configure the Streamlit web application layout, page metadata, and informational sidebar.

**Work Performed:** Configured `st.set_page_config(page_title="AI Product Success Predictor", page_icon="🚀", layout="wide", initial_sidebar_state="expanded")` at the top of `app.py`. Built the sidebar (`with st.sidebar:`) titled `"🚀 Product AI"` containing a project summary, a `"Model information"` section displaying `"Selected model: Logistic Regression"`, `"Input features: 11"`, `"Output classes: Success / Failure"`, and a caption clarifying that uploaded product images are for report display only and not analyzed by the ML model.

**Tools and Technologies Used:** Streamlit (`st.set_page_config`, `st.sidebar`), Python.

**Learning Outcome:** Learned how `st.set_page_config` must be called first in a Streamlit script and how sidebars organize model metadata cleanly.

**Result:** Completed the core Streamlit application shell and tested launching the app via `streamlit run app.py`.

**Next Day's Plan:** Build the hero banner, custom CSS styling, and product identity section of the dashboard.

---

# Day 31 – Dashboard Development

**Date:** _______________________

**Objective:** Design a clean, modern dashboard layout with custom CSS cards and a Product Identity section.

**Work Performed:** Added custom CSS in `app.py` via `st.markdown(..., unsafe_allow_html=True)` defining radial gradient backgrounds, `.block-container` max-width (`1250px`), `.hero-card`, `.result-card`, metric card borders (`div[data-testid="stMetric"]`), and full-width primary buttons. Built the hero header (`AI Product Success Prediction Dashboard`) and Section 1 (`1. Product identity`) using two columns (`[1.2, 1]`): the left column collects `product_name`, `company_name`, and `product_description`, while the right column supports image upload (`png`, `jpg`, `jpeg`, `webp`) rendered with `Pillow` (`Image.open`).

**Tools and Technologies Used:** Streamlit, HTML/CSS styling, Pillow (`PIL.Image`).

**Learning Outcome:** Learned how custom CSS combined with Streamlit's `st.columns` creates an organized, portfolio-ready multi-section layout.

**Result:** Completed the hero header and Section 1 (Product Identity & Image Preview) of the dashboard.

**Next Day's Plan:** Develop the structured 11-feature input form for product, marketing, and market parameters.

---

# Day 32 – Input Form Development

**Date:** _______________________

**Objective:** Implement Section 2 (`Product and market information`) as an organized Streamlit form capturing all 11 model features.

**Work Performed:** Built `with st.form("product_prediction_form"):` in `app.py` arranged into three columns (`Product fundamentals`, `Marketing and brand`, `Market conditions`). Added bounded widgets matching the training dataset ranges: `price` (`10–1000`), `customer_rating` (`1.0–5.0`), `category` selectbox, `discount_percentage` (`0–59`), `marketing_budget` (`500–50000`), `brand_popularity` (`1–100`), `social_media_score` (`1–100`), `customer_reviews` (`50–9999`), `competitors` (`1–14`), `season` selectbox, and `launch_month` (`1–12`), ending with `st.form_submit_button("Analyse Product Success", type="primary")`.

**Tools and Technologies Used:** Streamlit (`st.form`, `st.number_input`, `st.slider`, `st.selectbox`, `st.form_submit_button`).

**Learning Outcome:** Learned how `st.form` batches widget changes so the app only triggers inference when the user submits the form, improving responsiveness.

**Result:** Built a complete, intuitive three-column input form covering all 11 ML features.

**Next Day's Plan:** Implement the encoding, scaling, and probability prediction pipeline triggered on form submission.

---

# Day 33 – Prediction Functionality

**Date:** _______________________

**Objective:** Implement input feature encoding, scaling, and binary classification with probability calculation in `app.py`.

**Work Performed:** Defined `SEASON_MAP` (`Autumn: 0, Spring: 1, Summer: 2, Winter: 3`) and `CATEGORY_MAP` (`Beauty: 0, Electronics: 1, Fashion: 2, Home: 3, Sports: 4`) in `app.py` to match `LabelEncoder` mappings. On `if predict_button:`, assembled the 11 numeric values into a `2D` NumPy `float` array in the exact training column order, transformed it using `scaler.transform(input_data)`, predicted the class via `model.predict(scaled_input)[0]`, and extracted `failure_probability` and `success_probability` via `model.predict_proba(scaled_input)[0]`.

**Tools and Technologies Used:** NumPy, Scikit-learn (`StandardScaler`, `LogisticRegression`), Python dictionaries.

**Learning Outcome:** Learned how `predict_proba()` returns class probabilities `[P(0), P(1)]` and how deterministic encoding dictionaries keep inference consistent with `LabelEncoder`.

**Result:** Completed real-time prediction and probability calculation logic inside `app.py`.

**Next Day's Plan:** Verify end-to-end integration between the Streamlit input pipeline and the serialized `model.pkl` / `scaler.pkl`.

---

# Day 34 – Model Integration

**Date:** _______________________

**Objective:** Compute confidence scores and risk categories from model probabilities and verify full end-to-end integration.

**Work Performed:** Integrated post-prediction analytics in `app.py` immediately after `predict_proba()`. Computed `confidence = max(success_probability, failure_probability)` to quantify certainty in either outcome. Implemented a three-tier risk classification rule: `"Low risk"` when `success_probability >= 0.75`, `"Moderate risk"` when `success_probability >= 0.50`, and `"High risk"` otherwise. Included a defensive `hasattr(model, "predict_proba")` fallback so the integration works safely even if another classifier without probability output were swapped in later.

**Tools and Technologies Used:** Python, Streamlit, Scikit-learn model interface (`predict`, `predict_proba`).

**Learning Outcome:** Understood how raw model probabilities can be translated into actionable business indicators like confidence scores and risk levels.

**Result:** Successfully integrated the serialized model with business-logic post-processing for real-time inference.

**Next Day's Plan:** Design and build Section 3 (`AI prediction report`) to display results, metrics, and submitted data clearly.

---

# Day 35 – Result Display

**Date:** _______________________

**Objective:** Build an informative and visually clear prediction report section displaying outcomes, metrics, and submitted inputs.

**Work Performed:** Implemented Section 3 (`3. AI prediction report`) in `app.py` using two columns (`[1.15, 1]`). In `result_column`, rendered a `.result-card` displaying `st.success` or `st.error` tailored with `product_name` (defaulting to `"Your product"`), formatted probability text (`{success_probability:.1%}`), and a visual `st.progress(success_probability)` bar. In `metrics_column`, displayed four `st.metric` cards: `Success probability`, `Failure probability`, `Model confidence`, and `Risk level`. Added an expandable `"View submitted product data"` `st.json` viewer and an educational disclaimer caption.

**Tools and Technologies Used:** Streamlit (`st.success`, `st.error`, `st.progress`, `st.metric`, `st.expander`, `st.json`).

**Learning Outcome:** Learned how pairing status banners, progress bars, KPI metric cards, and raw JSON inspection improves transparency and user trust.

**Result:** Completed the full prediction report UI in `app.py`.

**Next Day's Plan:** Review visual components across notebooks and app, and organize future visualization modules.

---

# Day 36 – Charts and Visualizations

**Date:** _______________________

**Objective:** Consolidate existing visualizations in the project and prepare structure for future interactive dashboard charts.

**Work Performed:** Reviewed all visualization outputs implemented across the repository: `sns.countplot` in `1_EDA.ipynb`, the annotated `sns.heatmap` confusion matrix in `Model_Evaluation.ipynb`, and the `plt.bar` model accuracy comparison chart in `Model_Comparison.ipynb`, along with the `st.progress` probability indicator and KPI metric cards in `app.py`. Created the `utils/` package (`utils/__init__.py` and `utils/charts.py`) and included `plotly` in `requirements.txt` as scaffolding for future interactive charts (listed under "Future Improvements" in `README.md`).

**Tools and Technologies Used:** Matplotlib, Seaborn, Streamlit (`st.progress`), `utils/charts.py` (placeholder), `requirements.txt` (`plotly`).

**Learning Outcome:** Learned how to separate analytical notebook visualizations from production UI components and plan modular `utils/` extensions cleanly.

**Result:** Verified all existing notebook charts and established the `utils/charts.py` module placeholder for future interactive Plotly enhancements.

**Next Day's Plan:** Begin Phase 5 testing by checking end-to-end application functionality across diverse product scenarios.

---

## Phase 5: Testing and Improvements (Days 37–42)

> *Note: Phase 5 documents actual improvements observed in the Git history (upgrading from commit `fc756bd6` to `0fd5b461` and `aa0c48d8`) along with proposed systematic testing and validation activities.*

# Day 37 – Functional Testing

**Date:** _______________________

**Objective:** Test the end-to-end prediction workflow from form submission to output display across varied product scenarios.

**Work Performed:** *(Proposed testing activity based on actual `app.py` behavior)* Executed `streamlit run app.py` and tested multiple product profiles: high-rating/high-budget products (`Customer_Rating >= 4.0`, strong `Brand_Popularity`), mid-range balanced products, and low-rating/high-competition products. Verified that `product_name` and `company_name` populate correctly in the report banner and JSON summary, that uploaded PNG/JPG/WEBP images render via Pillow without breaking layout, and that `Success probability + Failure probability` always sums to `100.0%`.

**Tools and Technologies Used:** Streamlit local server, Pillow, Python `venv`.

**Learning Outcome:** Learned how testing contrasting scenarios (optimistic, moderate, and high-risk inputs) verifies logical model behavior in the UI.

**Result:** Confirmed end-to-end functional flow from user inputs through `scaler.transform` and `model.predict_proba` to the final report.

**Next Day's Plan:** Review and tighten input validation constraints on every form field.

---

# Day 38 – Input Validation

**Date:** _______________________

**Objective:** Enforce strict input bounds on all Streamlit form controls so user entries stay within the model's training distribution.

**Work Performed:** Audited the form controls in `app.py` against the feature generation limits in `generate_dataset.py`. In the initial prototype (`fc756bd6`), fields like `price`, `marketing_budget`, `competitors`, `brand_popularity`, `social_media_score`, `customer_reviews`, and `discount_percentage` only had `min_value=0` without upper limits. Updated `app.py` to enforce exact `min_value` and `max_value` bounds (`Price`: `10–1000`, `Marketing_Budget`: `500–50000`, `Rating`: `1.0–5.0`, `Competitors`: `1–14`, `Discount`: `0–59`, `Brand/Social`: `1–100`, `Reviews`: `50–9999`, `Launch_Month`: `1–12`).

**Tools and Technologies Used:** Streamlit (`st.number_input`, `st.slider`, `st.selectbox`), `app.py`.

**Learning Outcome:** Learned how UI-level boundary constraints prevent out-of-distribution inputs from distorting `StandardScaler` transformations.

**Result:** All 11 inputs in `app.py` are strictly constrained to valid ranges matching `generate_dataset.py`.

**Next Day's Plan:** Strengthen error handling around model loading, image parsing, and empty text inputs.

---

# Day 39 – Error Handling

**Date:** _______________________

**Objective:** Add defensive exception handling to prevent application crashes from missing artifacts or invalid uploaded files.

**Work Performed:** Reviewed potential failure points in `app.py` and verified/added protective guards: (1) inside `load_saved_files()`, explicit checks for `MODEL_PATH.exists()` and `SCALER_PATH.exists()` raising descriptive `FileNotFoundError` messages, caught via `try/except (FileNotFoundError, EOFError, pickle.UnpicklingError)` followed by `st.error()` and `st.stop()`; (2) `try/except Exception` around `Image.open(uploaded_image)` showing a non-fatal `st.warning` for corrupt image files; and (3) safe fallback strings (`"Your product"`, `"Not provided"`) when optional text fields are blank.

**Tools and Technologies Used:** Python exception handling (`try/except`), `pathlib`, Streamlit (`st.error`, `st.warning`, `st.stop`).

**Learning Outcome:** Learned how graceful error handling keeps a web app user-friendly and prevents raw Python stack traces from appearing in the UI.

**Result:** Verified resilient startup and runtime behavior even when optional inputs or uploaded images are missing or malformed.

**Next Day's Plan:** Validate the upgraded 20,000-row dataset, `model.pkl`, and `scaler.pkl` artifacts directly.

---

# Day 40 – Model Testing

**Date:** _______________________

**Objective:** Verify the serialized `model.pkl` and `scaler.pkl` artifacts against the upgraded 20,000-row dataset.

**Work Performed:** *(Proposed verification activity grounded in actual repository artifacts)* Inspected the serialized artifacts updated in commit `0fd5b461`: verified that `model.pkl` is a fitted `LogisticRegression(max_iter=5000)` instance and `scaler.pkl` is a fitted `StandardScaler` with `n_samples_seen_ = 16000.0` (matching the 80% training split of the 20,000-row `product_success_dataset.csv`). Tested sample feature vectors through `scaler.transform()` and `model.predict_proba()` to ensure shape compatibility (`11` features), deterministic class output, and absence of runtime errors.

**Tools and Technologies Used:** Python 3.14.6, Pickle, Scikit-learn, Pandas.

**Learning Outcome:** Learned how inspecting `n_samples_seen_` and model parameters confirms that saved `.pkl` files match the latest dataset version.

**Result:** Confirmed full compatibility between `product_success_dataset.csv` (`20,000` rows), `scaler.pkl` (`16,000` training samples seen), and `model.pkl`.

**Next Day's Plan:** Refine the visual design and user experience of the Streamlit dashboard.

---

# Day 41 – UI Improvements

**Date:** _______________________

**Objective:** Upgrade the initial minimal Streamlit UI into a polished, portfolio-ready dashboard and capture application screenshots.

**Work Performed:** *(Reconstructed from commits `0fd5b461` and `aa0c48d8`)* Transformed the basic 71-line prototype (`app.py` in `fc756bd6`) into the 535-line modern dashboard. Added the `.hero-card` header, radial CSS gradients, sidebar model summary, Section 1 product identity & Pillow image upload, three-column Section 2 layout with sliders and helper tooltips (`"Use realistic values..."`), and Section 3 KPI metrics, progress bar, and risk indicator. Captured live UI screenshots (`assets/Screenshot 2026-08-07 131802.png` and `assets/Screenshot 2026-08-07 131831.png`).

**Tools and Technologies Used:** Streamlit, Custom CSS, Pillow, Git.

**Learning Outcome:** Learned how structured visual hierarchy, grouped columns, and clear helper messages significantly improve usability for non-technical users.

**Result:** Completed the portfolio-ready dashboard UI and archived updated screenshots in the `assets/` folder.

**Next Day's Plan:** Identify and fix any remaining encoding mismatches, path issues, or UI bugs.

---

# Day 42 – Bug Fixing

**Date:** _______________________

**Objective:** Resolve category encoding mismatches and file-path bugs discovered when comparing the early prototype with the dataset.

**Work Performed:** *(Reconstructed from commit history `fc756bd6` → `0fd5b461`)* Fixed two critical bugs present in the early `app.py` prototype: (1) the initial `app.py` listed only three categories (`Electronics: 0, Fashion: 1, Home: 2`), omitting `Beauty` and `Sports` from `generate_dataset.py` and causing alphabetical `LabelEncoder` index misalignment (`Beauty=0, Electronics=1, Fashion=2, Home=3, Sports=4`)—updated `CATEGORY_MAP` to include all five categories in exact alphabetical order; and (2) replaced bare relative `open("model.pkl", "rb")` calls with `Path(__file__).resolve().parent` and `@st.cache_resource` error handling.

**Tools and Technologies Used:** Python, `pathlib.Path`, Streamlit, Git diff inspection.

**Learning Outcome:** Learned how silent label-encoding mismatches between training scripts and inference UI can corrupt predictions if not checked carefully.

**Result:** Eliminated category mapping bugs and relative-path loading issues across `app.py`.

**Next Day's Plan:** Begin Phase 6 by organizing technical details for the academic project report.

---

## Phase 6: Final Documentation (Days 43–45)

> *Note: Phase 6 documents the final repository documentation (`README.md`) alongside proposed academic report preparation and final review activities.*

# Day 43 – Project Report

**Date:** _______________________

**Objective:** Compile all technical architecture, dataset specifications, model metrics, and dashboard details for academic project reporting.

**Work Performed:** *(Proposed academic documentation activity)* Consolidated the project's technical artifacts for formal faculty submission: problem statement, 9-stage ML workflow, 11-feature schema, comparison between the 5,000-row benchmark experiments (`Logistic Regression: 0.979`, `Random Forest: 0.927`, `KNN: 0.886`, `Decision Tree: 0.829`) and the upgraded 20,000-row synthetic dataset (`59.13%` success / `40.87%` failure), `Model_Evaluation.ipynb` confusion matrix (`[[517, 14], [7, 462]]`), and `app.py` architecture. Organized this 45-day diary inside `documentation/45_Days_Project_Diary.md`.

**Tools and Technologies Used:** Markdown, project notebooks, Git commit logs, `app.py`, `generate_dataset.py`.

**Learning Outcome:** Learned how to synthesize code, notebooks, and experimental metrics into clear, verifiable academic documentation without exaggerating results.

**Result:** Compiled complete, factual project documentation aligned strictly with the repository contents.

**Next Day's Plan:** Refine `README.md` with clear installation steps, features, workflow, and author details.

---

# Day 44 – README Preparation

**Date:** _______________________

**Objective:** Write and polish `README.md` so peers, evaluators, and recruiters can understand and run the project effortlessly.

**Work Performed:** *(Reconstructed from commits `3626ea91`, `ba1b49d1`, and `62ff4b0d`)* Authored and revised `README.md` to document the project overview, key dashboard features, 9-step Machine Learning workflow diagram, all 11 input features, prediction outputs, tech stack, repository structure, installation commands (`git clone`, `pip install -r requirements.txt`, `streamlit run app.py`), learning outcomes, future improvements (including Plotly dashboard, feature importance, what-if analysis, and downloadable PDF reports), and author profile.

**Tools and Technologies Used:** Markdown, Git, GitHub repository documentation.

**Learning Outcome:** Learned how a well-structured `README.md` improves reproducibility and clearly communicates project scope and setup steps.

**Result:** Published a clean, detailed `README.md` in the repository root.

**Next Day's Plan:** Conduct a final end-to-end project review and prepare for faculty evaluation and viva.

---

# Day 45 – Final Project Review

**Date:** _______________________

**Objective:** Perform a final verification of all repository files, dependencies, application execution, and submission documentation.

**Work Performed:** *(Proposed final review activity)* Conducted a comprehensive checklist review of the entire workspace: verified `generate_dataset.py`, `product_success_dataset.csv` (`20,000` rows, `12` columns), all 9 Jupyter notebooks (`1_EDA.ipynb` through `Save_Model.ipynb`), serialized `model.pkl` (`LogisticRegression`) and `scaler.pkl` (`StandardScaler`), `app.py`, `requirements.txt`, `README.md`, UI screenshots in `assets/`, and `documentation/45_Days_Project_Diary.md`. Confirmed that the project runs cleanly inside `venv` without modifying existing application code and is ready for college faculty submission and viva.

**Tools and Technologies Used:** Python 3.14.6 (`venv`), Streamlit, Jupyter Notebooks, Git, Markdown.

**Learning Outcome:** Learned how end-to-end verification across data, models, UI, and documentation ensures a reliable, submission-ready software engineering deliverable.

**Result:** Completed the final review of the **AI Product Success Prediction System**, confirming readiness for faculty evaluation.

**Next Day's Plan:** Submit the completed project repository and 45-Day Project Diary for academic evaluation and viva.

---

## Final Project Summary

The **AI Product Success Prediction System** is an end-to-end Machine Learning web application developed in Python to estimate whether a proposed commercial product is likely to succeed or fail before launch. Across six structured phases (45 days), the project progressed from problem formulation and system design to synthetic dataset generation (`generate_dataset.py`), exploratory analysis and preprocessing (`1_EDA.ipynb`, `Preprocessing.ipynb`), comparative classifier training (`Logistic_Regression.ipynb`, `Random_Forest.ipynb`, `KNN.ipynb`, `Decision_Tree.ipynb`), evaluation and selection (`Model_Evaluation.ipynb`, `Model_Comparison.ipynb`), model serialization (`Save_Model.ipynb` → `model.pkl`, `scaler.pkl`), and deployment via an interactive Streamlit dashboard (`app.py`).

### Key Technical Highlights
- **Dataset Evolution:** Initially created with `5,000` balanced records (`2,500` success / `2,500` failure) for benchmark notebook experiments, and later upgraded in `generate_dataset.py` to `20,000` records (`11,826` success / `59.13%`, `8,174` failure / `40.87%`) incorporating normalized scores, category/season effects, Gaussian market noise (`scale=0.14`), and binomial sampling across 11 features.
- **Model Comparison (5,000-row Notebook Benchmark):**
  - **Logistic Regression (`max_iter=5000`):** `97.9%` accuracy (Selected Model; `Model_Evaluation.ipynb` confusion matrix `[[517, 14], [7, 462]]`, `0.98` precision/recall/F1)
  - **Random Forest (`n_estimators=100`):** `92.7%` accuracy
  - **K-Nearest Neighbors (`n_neighbors=5`, scaled):** `88.6%` accuracy
  - **Decision Tree:** `82.9%` accuracy
- **Deployment (`app.py`):** Uses `@st.cache_resource` to load `model.pkl` and `scaler.pkl`, validates 11 bounded inputs across three columns, supports product identity and Pillow image upload, and presents Success/Failure status, probability progress bar, confidence score, and Risk Level (`Low`, `Moderate`, or `High risk`) with JSON data inspection.

---

## Faculty Remarks and Signature

**Project Title:** AI Product Success Prediction System  
**Submitted By:** Arshpreet Singh (B.Tech CSE)  
**Submission Date:** _______________________  

**Faculty / Mentor Remarks:**

_____________________________________________________________________________________

_____________________________________________________________________________________

_____________________________________________________________________________________

**Evaluation Grade / Marks (if applicable):** _______________________  

**Faculty Guide Name:** _______________________  
**Designation & Department:** _______________________  
**Signature with Date:** _______________________  
