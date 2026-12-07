# mlops_project
### Data Sources
- https://www.eia.gov/dnav/pet/pet_pri_gnd_a_epm0_pte_dpgal_w.htm
- https://fred.stlouisfed.org/series/DGS10
- https://fred.stlouisfed.org/series/DCOILWTICO
- https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WCRFPUS2
- https://fred.stlouisfed.org/series/T10YIE?
- https://fred.stlouisfed.org/series/DFF?
- https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=WCESTUS1


### Run the Streamlit application locally (Until online implementation is complete)
#### In a local terminal run:
- cd Gasoline_Price_Prediction
- conda create -n gasoline_app python=3.11 -y
- conda activate gasoline_app
- pip install -r requirements.txt
- streamlit run Home.py
