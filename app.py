import streamlit as st
import pandas as pd

st.set_page_config(page_title="Control Deuda QM", layout="wide")
st.title("Control Deuda QM")

if "deudas" not in st.session_state:
    st.session_state.deudas = []

with st.form("form"):
    nombre = st.text_input("Nombre")
    monto = st.number_input("Monto ($)", min_value=0)
    tipo = st.selectbox("Tipo", ["Debo yo", "Me deben"])
    enviar = st.form_submit_button("Agregar")
    if enviar and nombre and monto > 0:
        st.session_state.deudas.append({"Nombre": nombre, "Monto": monto, "Tipo": tipo})
        st.success("Agregado!")

if st.session_state.deudas:
    df = pd.DataFrame(st.session_state.deudas)
    st.dataframe(df, use_container_width=True)
    st.metric("Yo debo", f"${df[df['Tipo']=='Debo yo']['Monto'].sum():,.0f}")
    st.metric("Me deben", f"${df[df['Tipo']=='Me deben']['Monto'].sum():,.0f}")
