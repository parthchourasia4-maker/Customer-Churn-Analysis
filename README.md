# 📊 Telecom Customer Churn Prediction

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-orange?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-red?logo=streamlit&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
[![Live Demo](https://img.shields.io/badge/Live-Demo-success)](https://customer-churn-analysis-d5rqj8h7p2rmebqntjbhcf.streamlit.app/)

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to churn based on customer demographics, account details, and subscribed services.

This project covers the complete Machine Learning pipeline including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, evaluation, model serialization, and deployment using Streamlit.

## 🌐 Live Demo

🚀 **Try the application here:**

https://https://customer-churn-analysis-d5rqj8h7p2rmebqntjbhcf.streamlit.app

📂 Repository:

https://github.com/parthchourasia4-maker/Customer-Churn-Analysis


💼 LinkedIn: https://www.linkedin.com/in/YOUR-LINKEDIN/

🐙 GitHub: https://github.com/parthchourasia4-maker

---

# 🎯 Project Objective

The objective of this project is to predict customers who are likely to leave a telecom service provider. Early churn prediction enables businesses to improve customer retention strategies, reduce revenue loss, and make data-driven decisions.

---

# 🚀 Features

- 📊 Interactive Streamlit Web Application
- 🤖 Real-Time Customer Churn Prediction
- 📈 Churn Probability Analysis
- ⚠ Customer Risk Level Dashboard
- 💡 Business Recommendations
- 📋 Prediction Explanation
- 📄 Professional EDA Report
- 💾 Saved ML Model using Joblib
- 📱 Responsive User Interface

---

# 🛠 Tech Stack

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
---

# 📂 Project Structure

```text
Telecom Customer Churn/

├── Telecom_Customer_Churn_Prediction.ipynb
├── app.py
├── customer_churn_model.pkl
├── scaler.pkl
├── screenshots
├── model_columns.pkl
├── Customer_Churn_EDA_Report.pdf
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dataset

- **Dataset:** IBM Telco Customer Churn Dataset
- **Total Records:** 7,043 Customers
- **Target Variable:** Churn
- **Problem Type:** Binary Classification

The dataset contains customer demographic information, account details, subscribed services, billing information, and churn status.

---

# 🔄 Project Workflow

```text
Data Collection
      │
      ▼
Data Cleaning
      │
      ▼
Exploratory Data Analysis (EDA)
      │
      ▼
Feature Engineering
      │
      ▼
Data Preprocessing
      │
      ▼
Train-Test Split
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Model Deployment (Streamlit)
```

---

# 🧹 Data Preprocessing

The following preprocessing techniques were performed before training the model:

- Removed unnecessary columns
- Handled missing values
- Converted categorical features into numerical format
- Applied Label Encoding for binary categorical variables
- Applied One-Hot Encoding for multi-category features
- Standardized numerical features using StandardScaler
- Split the dataset into training and testing sets
---

# 🤖 Machine Learning Models

Three Machine Learning classification models were trained and evaluated to identify the most suitable model for customer churn prediction.

| Model | Accuracy |
|--------|---------:|
| Logistic Regression | **79.84%** |
| Random Forest Classifier | **77.86%** |
| Decision Tree Classifier | **72.46%** |

### ✅ Final Model Selected

**Logistic Regression**

It was selected because it achieved the highest accuracy while providing better generalization and fast prediction for binary classification.

---

# 📈 Model Performance

The model was evaluated using multiple classification metrics.

## 📊 Key Insights

During exploratory data analysis, several patterns were observed:

- Customers with month-to-month contracts showed a higher churn rate.
- Higher monthly charges were associated with increased churn.
- Customers with shorter tenure were more likely to leave.
- Lack of online security and technical support increased churn risk.
- Long-term contract customers had significantly lower churn rates.

### Evaluation Metrics

- Accuracy Score
- Confusion Matrix
- Precision
- Recall
- F1-Score
- Classification Report

### Final Accuracy

**79.84%**

---

# ⭐ Feature Importance

Feature importance analysis showed that the following variables have the greatest influence on customer churn prediction:

- Contract Type
- Tenure
- Monthly Charges
- Total Charges
- Internet Service
- Online Security
- Payment Method
- Senior Citizen

These insights can help telecom companies identify high-risk customers and improve retention strategies.

---

# 📄 Exploratory Data Analysis (EDA)

A detailed Exploratory Data Analysis report is included in this repository.

**EDA Report Includes**

- Data Cleaning
- Missing Value Analysis
- Feature Distribution
- Correlation Analysis
- Churn Distribution
- Business Insights
- Feature Importance
- Final Conclusions

📁 **File:** `Customer_Churn_EDA_Report.pdf`
### 📥 Project Files

- 📄 Customer_Churn_EDA_Report.pdf
- 📓 Telecom_Customer_Churn_Prediction.ipynb
---

# 📱 Streamlit Web Application

The trained model is deployed using **Streamlit**, allowing users to interact with the model through a simple web interface.

### Key Features

- Enter customer details through an interactive form
- Predict customer churn in real time
- Display churn probability
- Show customer risk level
- Provide business recommendations
- Explain the prediction using customer attributes

The application is designed to simulate a business-friendly dashboard for churn prediction.
---

# 📸 Project Screenshots

## 📸 Project Screenshots

### 🏠 Home Page

![Home Page](screenshots/Home_Dashboard.png)

The homepage displays the project overview, selected machine learning model, model accuracy, dataset information, and the complete ML pipeline.

---

### 📝 Customer Input Form

![Customer Input Form](screenshots/Customer_input_form.png)

Users can enter customer demographic information, billing details, subscribed services, and account information to perform real-time churn prediction.

---

### 📊 Prediction Dashboard

![Prediction Dashboard](screenshots/Prediction_Dashboard.png)

The dashboard displays:

- Churn Probability
- Customer Risk Level
- Prediction Confidence
- Suggested Business Actions

---

### 💡 Prediction Explanation

![Prediction Explanation](screenshots/Prediction_Explanation.png)

The application also provides a short explanation describing why the model predicted a particular outcome based on important customer attributes.

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/parthchourasia4-maker/Customer-Churn-Analysis.git
```

Move to the project directory:

```bash
cd Customer-Churn-Analysis
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

# 💡 Business Impact

This project demonstrates how Machine Learning can help telecom companies:

- Identify customers who are at high risk of churn.
- Improve customer retention strategies.
- Reduce revenue loss.
- Support data-driven business decisions.
- Enable proactive customer engagement through predictive analytics.