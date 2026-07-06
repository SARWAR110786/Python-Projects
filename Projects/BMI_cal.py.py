import streamlit as st 
import pandas as pd


# command to run the app:
# python -m streamlit run BMI_cal.py.py

st.title("BMI Calculator")
st.caption("By Sarwar")

height = st.slider("Enter Your Height (in CM)", 100, 250, 175)
weight = st.slider("Enter Your Weight (in KG)", 40, 200, 70)

bmi = weight /((height/100) ** 2)


st.write(f"YourBMi is {bmi:.2f}")

st.write("### BMI categories  ###")
st.write("- Underweight: BMi less than 18.5")
st.write("- Normal weight: BMI between 10.5 and 24.9")
st.write("- Overweight: BMI between 25 and 29.9")
st.write("- Obsesity: BMI 30 or greater")