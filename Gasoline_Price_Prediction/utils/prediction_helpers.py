import pandas as pd
import numpy as np

#Make the linear model crude oil, treasury yield, and gas prices predictions
def make_prediction(inputs, models):
    #Predict crude oil price using the linear regression model
    crude_inputs = pd.DataFrame([{"Oil_Production": inputs["Oil_Production"], "Oil_Stocks": inputs["Oil_Stocks"]}])
    predicted_crude = models["crude_model"].predict(crude_inputs)[0]

    #Predict treasury yield using the linear regression model
    yield_inputs = pd.DataFrame([{"Inflation": inputs["Inflation"], "Federal_Funds": inputs["Federal_Funds"]}])
    predicted_yield = models["yield_model"].predict(yield_inputs)[0]

    #Predict gas price using the linear regression model
    gas_inputs = pd.DataFrame([{"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Current_Gas_Price": inputs["Current_Gas_Price"]}])
    predicted_gas = models["gas_model"].predict(gas_inputs)[0]

    return {"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Predicted_Gas": predicted_gas}

#Make the random forest crude oil, treasury yield, and gas prices predictions
def make_random_forest_prediction(inputs, models):
    #Predict crude oil price using the random forest model
    crude_inputs = pd.DataFrame([{"Oil_Production": inputs["Oil_Production"], "Oil_Stocks": inputs["Oil_Stocks"]}])
    predicted_crude = models["crude_model"].predict(crude_inputs)[0]

    #Predict treasury yield price using the random forest model
    yield_inputs = pd.DataFrame([{"Inflation": inputs["Inflation"], "Federal_Funds": inputs["Federal_Funds"]}])
    predicted_yield = models["yield_model"].predict(yield_inputs)[0]

    #Predict gas price using the random forest model
    gas_inputs = pd.DataFrame([{"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Current_Gas_Price": inputs["Current_Gas_Price"]}])
    predicted_gas = models["gas_model"].predict(gas_inputs)[0]

    return {"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Predicted_Gas": predicted_gas}

#Check that all required model inputs are present and numeric
def validate_inputs(inputs):
    required_inputs = ["Inflation", "Federal_Funds", "Oil_Production", "Oil_Stocks", "Current_Gas_Price"]

    for column in required_inputs:
        if column not in inputs:
            raise ValueError(f"Missing required input: {column}")

        if not np.isfinite(float(inputs[column])):
            raise ValueError(f"Invalid value for {column}")

    return True