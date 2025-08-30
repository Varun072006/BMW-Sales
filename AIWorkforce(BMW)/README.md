## Introduction

The BMW Car Sales Prediction project is designed to **predict whether a BMW car model will achieve high or low sales** based on various features, including the model, year, price, fuel type, transmission, color, and region. The project explores multiple machine learning algorithms such as **Random Forest, Decision Tree, Logistic Regression, k-NN, and XGBoost**, comparing their performance to determine the most effective model. Data preprocessing, feature engineering, and visualization are applied to better understand the dataset and improve prediction accuracy.  

The goal is to provide **insights for BMW sales strategy** and create a **user-friendly interface** using Streamlit for real-time predictions.

---


---

## **1. Data Preprocessing**

- Load dataset using **pandas**.
- Feature engineering:
  - **Car_Age** = 2025 - Year
- Handle categorical variables:
  - One-hot encode `Model`, `Region`, `Fuel_Type`, `Transmission`, `Color`
- Separate **features (X)** and **target (y)**:
  - Target: `Sales_Classification` (High → 1, Low → 0)
- Train-test split: 80% train, 20% test, stratified on the target.
- **Data balancing**: Use **SMOTE** to oversample the minority class (High Sales).

---

## **2. Key Visualizations**

- **Sales Volume Over Years**: Line plot showing total sales per year.
- **Price Distribution by Sales Classification**: Boxplot comparing price for High vs Low sales.
- **Car Age vs Sales Classification**: Boxplot showing age distribution by sales category.
- **Feature Correlation**: Heatmap to identify correlated features.

---

## **3. Machine Learning Algorithms**

The following algorithms are implemented and compared:

### **3.1 Random Forest**
- Ensemble of decision trees.
- Reduces overfitting compared to a single decision tree.
- Trained on balanced data (SMOTE).

### **3.2 Decision Tree**
- Single tree classifier.
- Splits features based on impurity (Gini/Entropy).
- Easy to interpret but prone to overfitting.

### **3.3 Logistic Regression**
- Linear model for binary classification.
- Predicts probability of High vs Low sales.

### **3.4 k-Nearest Neighbors (k-NN)**
- Classifies based on closest neighbors in feature space.
- Sensitive to feature scaling and dimensionality.

### **3.5 XGBoost**
- Gradient boosting algorithm.
- Handles sparse data and high-dimensional categorical features well.
- Hyperparameters tuned using **GridSearchCV** with **ROC-AUC** as the scoring metric.

---

## **4. Model Evaluation**

- Metrics used:
  - **Accuracy**
  - **F1 Score**
  - **ROC-AUC**
  - **Confusion Matrix**
- **ROC Curve** is plotted for each model to visualize the True Positive Rate vs False Positive Rate.
- The **best performing model** is selected based on **ROC-AUC** and **F1 Score**.

---

## **5. Model Comparison Table**

| Model                 | Accuracy | F1 Score | ROC-AUC |
|-----------------------|----------|----------|---------|
| Random Forest         | 0.69     | 0.55     | 0.50    |
| Decision Tree         | 0.68     | 0.54     | 0.49    |
| Logistic Regression   | 0.69     | 0.00     | 0.50    |
| k-NN                  | 0.67     | 0.48     | 0.50    |
| XGBoost               | 0.70     | 0.57     | 0.51    |

> **Note**: Values are sample results. After tuning XGBoost with hyperparameter search and cross-validation, ROC-AUC can improve.

---

## **6. Frontend Deployment (Streamlit)**

- `app.py` provides a **web interface** for predicting BMW sales.
- Users can input:
  - Model, Year, Price, Fuel Type, Transmission, Color, Region
- The app outputs:
  - Predicted Sales Classification (High / Low)
  - Probability of High Sales
- Uses **pickle** to load:
  - `best_model_rf.pkl` → trained Random Forest
  - `model_columns.pkl` → feature columns

## Screenshot
**web interface**

![Web interface](BMW.png)

---

## Conclusion

After preprocessing, balancing the dataset, and training multiple classification models, we find that **XGBoost (with hyperparameter tuning and cross-validation)** often provides the **best predictive performance** in terms of **F1 Score and ROC-AUC**.  

Key observations include:

- Imbalanced datasets require careful handling (e.g., SMOTE) for accurate minority class prediction.  
- Feature engineering, such as creating **Car_Age** and grouping categorical values, improves model performance.  
- Ensemble and boosting methods like **Random Forest and XGBoost** outperform simpler models on high-dimensional categorical data.  

The deployed Streamlit app enables **easy prediction of High or Low sales** for any BMW car configuration, making this project both practical and insightful for business decision-making.

---# BMW--Sales
# BMW--Sales
# BMW--Sales
# BMW--Sales
# BMW--Sales
# BMW--Sales
# BMW-Sales
# BMW-Sales
# BMW-Sales
# BMW-Sales
