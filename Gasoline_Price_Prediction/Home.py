import streamlit as st

st.set_page_config(page_title="Gasoline Price Prediction", page_icon="⛽", layout="wide")
st.title("⛽ U.S. Gasoline Price Prediction")
st.subheader("Forecasting weekly gasoline prices using economic indicators and multi-stage machine learning models")

#Project Overview
st.markdown("""
## Project Overview

The goal of this project is to predict **one-week-ahead U.S. gasoline prices** using historical energy market data and economic indicators.

Gasoline prices are influenced by a variety of factors, including crude oil prices, domestic oil production, crude oil inventories, inflation, and interest rates. Understanding the relationships between these variables can help explain and forecast changes in the gasoline market.

To explore these relationships, this project implements two different machine learning approaches:

- **Multi-stage Linear Regression**
- **Multi-stage Random Forest Regression**

Both approaches use the same general modeling structure, allowing their predictions to be compared using the same economic inputs.
""")


st.divider()

#Modeling Approach
st.header("Our Modeling Approach")

st.markdown("""
Instead of predicting gasoline prices directly from every available economic indicator, this project uses a **multi-stage modeling approach**.

The process consists of three interconnected models. The first two models forecast important economic variables, and their predictions are then used as inputs to the final gasoline price model.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("1. Crude Oil Prediction")

    st.write("""
    Estimates next week's crude oil price using:

    - Weekly U.S. crude oil production
    - Weekly U.S. crude oil inventories
    """)

with col2:
    st.subheader("2. Treasury Yield Prediction")

    st.write("""
    Estimates next week's Treasury yield using:

    - Breakeven inflation rate
    - Federal funds effective rate
    """)

with col3:
    st.subheader("3. Gasoline Price Prediction")

    st.write(""" Uses the predicted crude oil price and Treasury yield, along with the current gasoline price, to estimate next week's U.S. gasoline price.""")

st.divider()

#Modeling Techniques
st.header("Models Used")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Linear Regression")

    st.write("""
    Linear Regression models the relationships between the input variables and the target values using linear equations.

    This approach provides an interpretable model, making it possible to examine the estimated coefficients and understand how each variable contributes to a prediction.""")

with col2:
    st.subheader("Random Forest Regression")

    st.write("""
    Random Forest Regression combines predictions from multiple decision trees.

    Unlike Linear Regression, Random Forest can capture nonlinear relationships and interactions between variables. Feature importance charts and example decision trees are included to help interpret the model's predictions.
    """)

st.markdown("""
Both approaches follow the same three-stage structure. Comparing their results helps evaluate how different modeling techniques perform when forecasting weekly gasoline prices.
""")

st.divider()

#Application Pages
st.header("Explore the Application")
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Model Predictions")

    st.write("""
    Explore one-week-ahead predictions generated using the latest available economic and energy market data.

    - Compare Linear Regression and Random Forest predictions.
    - View predicted crude oil prices and Treasury yields.
    - Examine historical crude oil, Treasury yield, and gasoline prices.
    - Explore Random Forest feature importance.
    - Visualize representative decision trees from each modeling stage.
    """)

with col2:
    st.subheader("🧮 Custom Predictions")

    st.write("""
    Enter your own economic and energy market assumptions to see how they influence the predicted gasoline price.

    - Adjust inflation and federal funds rates.
    - Change crude oil production and inventory levels.
    - Enter a current gasoline price.
    - Compare predictions from both modeling approaches.
    """)


st.divider()

#Forecast Information
st.header("Forecast Information")

st.markdown("""
The application generates **one-week-ahead forecasts** based on the latest available weekly observations or user-provided inputs.

The predictions are estimates produced by trained machine learning models. Actual market prices may differ due to unexpected economic events, changes in energy supply and demand, and other factors not included in the models.
""")

st.caption("U.S. Gasoline Price Prediction | Multi-stage Linear Regression and Random Forest Regression")