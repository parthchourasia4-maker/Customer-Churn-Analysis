import streamlit as st
import pandas as pd
import joblib

# ----------------------------
# Load Model
# ----------------------------

model = joblib.load("customer_churn_model.pkl")
scaler = joblib.load("scaler.pkl")
model_columns = joblib.load("model_columns.pkl")

# ----------------------------
# Page Configuration
# ----------------------------

st.set_page_config(
    page_title="Telecom Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ----------------------------
# Custom CSS
# ----------------------------

st.markdown("""
<style>

.main{
    padding-top:2rem;
}

.stButton>button{
    width:100%;
    height:3.2em;
    font-size:18px;
    font-weight:bold;
    border-radius:12px;
}

.stMetric{
    border:1px solid #31333F;
    padding:15px;
    border-radius:10px;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
# 📊 Telecom Customer Churn Prediction

### Predict whether a telecom customer is likely to churn using Machine Learning.

---
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Model",
        "Logistic Regression"
    )

with col2:
    st.metric(
        "Accuracy",
        "79.84%"
    )

with col3:
    st.metric(
        "Dataset",
        "7043 Customers"
    )

st.markdown("---")

# ----------------------------
# Sidebar
# ----------------------------

st.sidebar.title("📊 Telecom Churn Predictor")

st.sidebar.header("Project Information")

st.sidebar.success("Model Loaded Successfully")

st.sidebar.markdown("""
### Machine Learning Pipeline

✅ Data Cleaning

✅ Feature Engineering

✅ Logistic Regression

✅ Model Evaluation

✅ Real-Time Prediction
""")

st.sidebar.markdown("---")

st.sidebar.info(
    "Developed by Parth Chourasia"
)

# ----------------------------
# Main Heading
# ----------------------------



st.markdown("---")

st.subheader("📝 Enter Customer Details")

with st.expander("Customer Information", expanded=True):

    col1, col2 = st.columns(2)


# ----------------------------
# Customer Inputs
# ----------------------------

    with col1:

        tenure = st.slider("Tenure (Months)", 0, 72, 12)

        monthly = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=70.0
        )

        total = st.number_input(
            "Total Charges",
            min_value=0.0,
            value=1000.0
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        senior = st.selectbox(
            "Senior Citizen",
            ["No", "Yes"]
        )

        partner = st.selectbox(
            "Partner",
            ["No", "Yes"]
        )

        dependents = st.selectbox(
            "Dependents",
            ["No", "Yes"]
        )

        phone = st.selectbox(
            "Phone Service",
            ["No", "Yes"]
        )

        multiple = st.selectbox(
            "Multiple Lines",
            ["No", "Yes"]
        )


    with col2:

        internet = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        contract = st.selectbox(
            "Contract",
            ["Monthly", "One year", "Two year"]
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Manual",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

        paperless = st.selectbox(
            "Paperless Billing",
            ["No", "Yes"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["No", "Yes"]
        )

        online_backup = st.selectbox(
            "Online Backup",
            ["No", "Yes"]
        )

        device_protection = st.selectbox(
            "Device Protection",
            ["No", "Yes"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["No", "Yes"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["No", "Yes"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["No", "Yes"]
        )

    st.markdown("---")

predict = st.button(
    "🚀 Predict Customer Churn",
    use_container_width=True
)
# ----------------------------
# Prediction
# ----------------------------

if predict:

    input_data = {
        "Gender": 1 if gender == "Male" else 0,
        "SeniorCitizen": 1 if senior == "Yes" else 0,
        "Partner": 1 if partner == "Yes" else 0,
        "Dependents": 1 if dependents == "Yes" else 0,
        "Tenure": tenure,
        "PhoneService": 1 if phone == "Yes" else 0,
        "MultipleLines": 1 if multiple == "Yes" else 0,
        "OnlineSecurity": 1 if online_security == "Yes" else 0,
        "OnlineBackup": 1 if online_backup == "Yes" else 0,
        "DeviceProtection": 1 if device_protection == "Yes" else 0,
        "TechSupport": 1 if tech_support == "Yes" else 0,
        "StreamingTV": 1 if streaming_tv == "Yes" else 0,
        "StreamingMovies": 1 if streaming_movies == "Yes" else 0,
        "PaperlessBilling": 1 if paperless == "Yes" else 0,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }

    input_df = pd.DataFrame([input_data])

    # One-Hot Encoding
    input_df["InternetService"] = internet
    input_df["Contract"] = contract
    input_df["PaymentMethod"] = payment

    input_df = pd.get_dummies(input_df)

    input_df = input_df.reindex(
        columns=model_columns,
        fill_value=0
    )

    scaled_data = scaler.transform(input_df)

    prediction = model.predict(scaled_data)
    probability = model.predict_proba(scaled_data)

    risk = probability[0][1] * 100

    # ----------------------------
    # Prediction Dashboard
    # ----------------------------

    st.markdown("---")

    st.header("📈 Prediction Dashboard")

    left, right = st.columns(2)

    with left:
        st.metric(
            label="Churn Probability",
            value=f"{risk:.2f}%"
        )

    with right:

        if risk >= 70:
            status = "🔴 High Risk"

        elif risk >= 40:
            status = "🟡 Medium Risk"

        else:
            status = "🟢 Low Risk"

        st.metric(
            label="Risk Level",
            value=status
        )

    st.progress(min(int(risk), 100))
    st.caption(f"Prediction Confidence : {risk:.2f}%")
    if prediction[0] == 1:

        st.error("⚠️ High Risk Customer")

        st.markdown("""
    ### 💡 Suggested Actions

    - 📞 Contact the customer personally
    - 💰 Offer loyalty discounts
    - 📄 Recommend a longer contract
    - 🎁 Provide personalized offers
    - 🛠 Improve customer support
    """)

    else:

        st.success("✅ Customer is likely to stay")

        st.markdown("""
    ### 💡 Suggested Actions

    - 🎉 Reward loyal customers
    - ⭐ Continue quality service
    - 🎁 Offer premium plans
    - ❤️ Maintain customer engagement
    """)
        

    st.markdown("---")
    st.subheader("📋 Why this Prediction?")

    reasons = []

    if tenure < 12:
        reasons.append("• Customer has a short tenure, which generally increases churn risk.")

    if contract == "Monthly":
        reasons.append("• Monthly contract customers are more likely to churn than long-term contract customers.")

    if monthly > 70:
        reasons.append("• Monthly charges are relatively high.")

    if online_security == "No":
        reasons.append("• Customer does not have Online Security.")

    if internet == "Fiber optic":
        reasons.append("• Customer uses Fiber Optic internet, which showed higher churn in the dataset.")

    if partner == "Yes":
        reasons.append("• Having a partner generally reduces churn risk.")

    if dependents == "Yes":
        reasons.append("• Customers with dependents are generally less likely to churn.")

    if len(reasons) == 0:
        st.success("No major churn risk factors were detected.")
    else:
        for reason in reasons:
            st.write(reason)
    st.markdown("---")

    st.markdown(
        """
    <center>

    Made with ❤️ using Streamlit | Scikit-Learn | Pandas

    </center>
    """,
    unsafe_allow_html=True
    )