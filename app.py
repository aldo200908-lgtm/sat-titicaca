import streamlit as st
import numpy as np

st.title("🌊 SAT Titicaca: Alerta Temprana")
st.write("Sistema de predicción de riesgo ambiental.")

temp = st.slider("Temperatura (°C)", 10.0, 20.0, 15.0)
nitratos = st.slider("Nitratos (mg/L)", 0.1, 2.0, 1.0)
fosfatos = st.slider("Fosfatos (mg/L)", 0.01, 0.5, 0.2)

if st.button("Analizar"):
    if nitratos > 1.5 and temp > 15:
        st.error("🚨 ALERTA: Riesgo alto.")
    else:
        st.success("✅ Estado: Estable.")
