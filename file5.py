import streamlit as st
import requests
#https://api.exchangerate-api.com/v4/latest/INR
st.title("INR conversion calculator")


amount=st.number_input("ENter a number in INR : ",min_value=1)

url="https://api.exchangerate-api.com/v4/latest/INR"

response=requests.get(url)
if response.status_code !=200:
    st.error("Failed to FETCH Conversion")

data=response.json()

uk=list(set(data["rates"].keys()))

target=st.selectbox("Convert to : ",uk)

if st.button("Convert"):
    rate=data["rates"][target]
    converted=rate*amount
    st.success(f"{amount} INR is converted to {converted} {target}")