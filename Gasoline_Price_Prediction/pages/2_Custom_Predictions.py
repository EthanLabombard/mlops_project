import streamlit as st
import pandas as pd
import joblib
from utils.prediction_helpers import make_prediction

st.set_page_config(page_title="Custom Prediction", page_icon="🔮", layout="wide")
st.title("🔮 Custom Gasoline Price Prediction")

st.write("""Change the economic indicators below to explore how different market conditions could influence next week's crude oil price, Treasury yield, and gasoline price.""")

#Load models and data
@st.cache_resource
def load_models():
    return joblib.load("models/models.pkl")

@st.cache_data
def load_data():
    df = pd.read_csv("data/weekly_combined.csv")
    df["Week of"] = pd.to_datetime(df["Week of"])
    df = df.sort_values("Week of").reset_index(drop=True)

    #Columns with missing values in the latest observation
    oil_columns = ["Weekly U.S. Field Production of Crude Oil  Thousand Barrels per Day", "Weekly U.S. Ending Stocks excluding SPR of Crude Oil  Thousand Barrels"]

    #Fill missing values using the previous available observation
    df[oil_columns] = df[oil_columns].ffill()

    return df

models = load_models()
df = load_data()

latest = df.iloc[-1]

st.info(
    f"Default inputs are based on the latest available data: "
    f"{latest['Week of'].strftime('%B %d, %Y')}."
)

st.divider()

#User inputs
st.header("Enter Economic Indicators")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Economic Indicators")

    inflation = st.number_input(
        "Breakeven Inflation Rate (%)",
        value=float(latest["Breakeven Inflation Rate"]),
        format="%.4f"
    )

    treasury_yield = st.number_input(
        "Current Market Yield on Treasury Securities (%)",
        value=float(latest["Market Yield on Treasury Securities"]),
        format="%.4f"
    )

    federal_funds = st.number_input(
        "Federal Funds Effective Rate (%)",
        value=float(latest["Federal Funds Efficiency Rate"]),
        format="%.4f"
    )

with col2:
    st.subheader("Oil and Gas Indicators")

    oil_production = st.number_input(
        "Weekly U.S. Field Production of Crude Oil (Thousand Barrels per Day)",
        value=float(latest["Weekly U.S. Field Production of Crude Oil  Thousand Barrels per Day"]),
        format="%.2f"
    )

    oil_stocks = st.number_input(
        "Weekly U.S. Crude Oil Stocks Excluding SPR (Thousand Barrels)",
        value=float(latest["Weekly U.S. Ending Stocks excluding SPR of Crude Oil  Thousand Barrels"]),
        format="%.2f"
    )

    current_gas = st.number_input(
        "Current Gasoline Price ($ per Gallon)",
        value=float(latest["Gas Price"]),
        format="%.4f"
    )

st.divider()

#Generate prediction
if st.button("Generate Prediction", type="primary", use_container_width=True):

    inputs = {
        "Inflation": inflation,
        "Federal_Funds": federal_funds,
        "Oil_Production": oil_production,
        "Oil_Stocks": oil_stocks,
        "Current_Gas_Price": current_gas
    }

    predictions = make_prediction(inputs, models)

    st.session_state["custom_predictions"] = predictions
    st.session_state["custom_inputs"] = inputs

#Display results
if "custom_predictions" in st.session_state:

    predictions = st.session_state["custom_predictions"]

    st.header("Your Predicted Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Predicted Crude Oil Price",
            f"${predictions['Predicted_Crude']:.2f}",
            delta=f"${predictions['Predicted_Crude'] - latest['Crude Oil Prices']:.2f}"
        )

    with col2:
        st.metric(
            "Predicted Treasury Yield",
            f"{predictions['Predicted_Yield']:.3f}%",
            delta=f"{predictions['Predicted_Yield'] - latest['Market Yield on Treasury Securities']:.3f} percentage points"
        )

    with col3:
        st.metric(
            "Predicted Gasoline Price",
            f"${predictions['Predicted_Gas']:.3f}",
            delta=f"${predictions['Predicted_Gas'] - current_gas:.3f}"
        )

    st.divider()

    #Historical charts with custom prediction added
    st.header("Historical Trends and Your Prediction")

    prediction_date = latest["Week of"] + pd.Timedelta(days=7)

    #Crude oil chart
    st.subheader("Crude Oil Prices")

    crude_plot = df[["Week of", "Crude Oil Prices"]].copy()
    crude_plot = crude_plot.rename(columns={"Crude Oil Prices": "Historical Price"})
    crude_plot.loc[len(crude_plot)] = [prediction_date, predictions["Predicted_Crude"]]
    crude_plot = crude_plot.rename(columns={"Historical Price": "Crude Oil Price"})

    st.line_chart(crude_plot.set_index("Week of"))

    # Treasury yield chart
    st.subheader("Market Yield on Treasury Securities")

    yield_plot = df[["Week of", "Market Yield on Treasury Securities"]].copy()
    yield_plot.loc[len(yield_plot)] = [prediction_date, predictions["Predicted_Yield"]]

    st.line_chart(yield_plot.set_index("Week of"))

    #Gasoline price chart
    st.subheader("Gasoline Prices")

    gas_plot = df[["Week of", "Gas Price"]].copy()

    gas_plot.loc[len(gas_plot)] = [prediction_date, predictions["Predicted_Gas"]]

    st.line_chart(gas_plot.set_index("Week of"))