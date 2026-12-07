import pandas as pd

#Make the crude oil, treasury yield, and gas prices predictions
def make_prediction(inputs, models):
    #Predict crude oil price
    crude_inputs = pd.DataFrame([{"Oil_Production": inputs["Oil_Production"], "Oil_Stocks": inputs["Oil_Stocks"]}])
    predicted_crude = models["crude_model"].predict(crude_inputs)[0]

    #Predict treasury yield
    yield_inputs = pd.DataFrame([{"Inflation": inputs["Inflation"], "Federal_Funds": inputs["Federal_Funds"]}])
    predicted_yield = models["yield_model"].predict(yield_inputs)[0]

    #Predict gasoline price
    gas_inputs = pd.DataFrame([{"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Current_Gas_Price": inputs["Current_Gas_Price"]}])
    predicted_gas = models["gas_model"].predict(gas_inputs)[0]

    return {"Predicted_Crude": predicted_crude, "Predicted_Yield": predicted_yield, "Predicted_Gas": predicted_gas}