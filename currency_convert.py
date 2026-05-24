from currency_converter import CurrencyConverter
import streamlit as st

c = CurrencyConverter()
st.title("Currency Converter")

st.write("Enter the amount and select the currencies to convert.")
amount = st.number_input("Amount", min_value=0.0, step=0.01)
from_currency = st.selectbox("From Currency", options=c.currencies)
to_currency = st.selectbox("To Currency", options=c.currencies)   
if st.button("Convert"):
    try:
        converted_amount = c.convert(amount, from_currency, to_currency)
        st.success(f"{amount} {from_currency} is equal to {converted_amount:.2f} {to_currency}.")
    except Exception as e:
        st.error(f"Error: {e}")