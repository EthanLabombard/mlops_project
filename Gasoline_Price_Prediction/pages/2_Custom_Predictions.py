import streamlit as st
import pandas as pd
import joblib
from utils.prediction_helpers import make_prediction, make_random_forest_prediction, validate_inputs

st.set_page_config(page_title="Custom Predictions", page_icon="🧮", layout="wide")
st.title("🧮 Custom Gasoline Price Predictions")
st.write("Enter your own economic and oil-market assumptions to generate one-week-ahead predictions using both multi-stage models.")

#Load models and data
@st.cache_resource
def load_models():
    linear_models = joblib.load("models/models.pkl")
    rf_models = joblib.load("models/random_forest_models.pkl")

    return linear_models, rf_models


@st.cache_data
def load_data():
    df = pd.read_csv("data/weekly_combined.csv")
    df["Week of"] = pd.to_datetime(df["Week of"])
    df = df.sort_values("Week of").reset_index(drop=True)

    oil_columns = ["Weekly U.S. Field Production of Crude Oil  Thousand Barrels per Day", "Weekly U.S. Ending Stocks excluding SPR of Crude Oil  Thousand Barrels"]

    df[oil_columns] = df[oil_columns].ffill()

    return df

linear_models, rf_models = load_models()
df = load_data()

#Find latest valid observation for default values
required_columns = ["Breakeven Inflation Rate", "Federal Funds Efficiency Rate", "Weekly U.S. Field Production of Crude Oil  Thousand Barrels per Day", "Weekly U.S. Ending Stocks excluding SPR of Crude Oil  Thousand Barrels", "Gas Price"]

valid_data = df.dropna(subset=required_columns)

if valid_data.empty:
    st.error("No observations contain all required model inputs.")
    st.stop()

latest = valid_data.iloc[-1]

st.caption(
    f"Default input values are based on the latest available observation: "
    f"{latest['Week of'].strftime('%B %d, %Y')}"
)

#Custom input form
st.header("Enter Model Inputs")

with st.form("custom_prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        inflation = st.number_input("Breakeven Inflation Rate", value=float(latest["Breakeven Inflation Rate"]), format="%.4f", help="Enter the current breakeven inflation rate.")

        federal_funds = st.number_input("Federal Funds Efficiency Rate", value=float(latest["Federal Funds Efficiency Rate"]), format="%.4f", help="Enter the current federal funds rate.")

        oil_production = st.number_input("Weekly U.S. Field Production of Crude Oil (Thousand Barrels per Day)", value=float(latest["Weekly U.S. Field Production of Crude Oil  Thousand Barrels per Day"]), format="%.2f")

    with col2:
        oil_stocks = st.number_input("Weekly U.S. Ending Stocks excluding SPR of Crude Oil (Thousand Barrels)", value=float(latest["Weekly U.S. Ending Stocks excluding SPR of Crude Oil  Thousand Barrels"]), format="%.2f")

        current_gas_price = st.number_input("Current U.S. Gasoline Price ($ per Gallon)", value=float(latest["Gas Price"]), format="%.3f")

    submitted = st.form_submit_button("Generate Predictions", use_container_width=True)

#Generate predictions
if submitted:
    inputs = {"Inflation": inflation, "Federal_Funds": federal_funds, "Oil_Production": oil_production, "Oil_Stocks": oil_stocks, "Current_Gas_Price": current_gas_price}

    try:
        validate_inputs(inputs)
        linear_predictions = make_prediction(inputs, linear_models)
        rf_predictions = make_random_forest_prediction(inputs, rf_models)

        #Save predictions so they remain visible after a rerun.
        st.session_state["custom_inputs"] = inputs
        st.session_state["linear_predictions"] = linear_predictions
        st.session_state["rf_predictions"] = rf_predictions

    except Exception as e:
        st.error(f"Unable to generate predictions: {e}")

#Display predictions
if ("linear_predictions" in st.session_state and "rf_predictions" in st.session_state):
    linear_predictions = st.session_state["linear_predictions"]
    rf_predictions = st.session_state["rf_predictions"]

    st.divider()
    st.header("Prediction Results")

    #Linear Regression
    st.subheader("Multi-stage Linear Regression")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Predicted Crude Oil Price", f"${linear_predictions['Predicted_Crude']:.2f}")

    with col2:
        st.metric("Predicted Treasury Yield", f"{linear_predictions['Predicted_Yield']:.3f}%")

    with col3:
        st.metric("Predicted Gasoline Price", f"${linear_predictions['Predicted_Gas']:.3f}")

    #Random Forest
    st.subheader("Multi-stage Random Forest")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Predicted Crude Oil Price", f"${rf_predictions['Predicted_Crude']:.2f}")

    with col2:
        st.metric("Predicted Treasury Yield", f"{rf_predictions['Predicted_Yield']:.3f}%")

    with col3:
        st.metric("Predicted Gasoline Price", f"${rf_predictions['Predicted_Gas']:.3f}")

    # Compare the gas predictions
    st.divider()
    st.header("Gasoline Price Comparison")

    comparison = pd.DataFrame({
        "Model": ["Current Gasoline Price", "Multi-stage Linear Regression", "Multi-stage Random Forest"],
        "Gasoline Price": [st.session_state["custom_inputs"]["Current_Gas_Price"], linear_predictions["Predicted_Gas"], rf_predictions["Predicted_Gas"]]
    })

    st.dataframe(comparison, hide_index=True, use_container_width=True)

    st.bar_chart(comparison.set_index("Model"))

    #Difference between models
    difference = (rf_predictions["Predicted_Gas"] - linear_predictions["Predicted_Gas"])

    st.info(
        f"The Random Forest prediction is ${abs(difference):.3f} "
        f"{'higher' if difference > 0 else 'lower' if difference < 0 else 'the same as'} "
        "the Linear Regression prediction."
    )