import streamlit as st

# 1. Títulos y jerarquía de texto
st.title("🚀 Mi primera página web con Streamlit")
st.header("1. ¡Hola, Data Science!")
st.subheader("Creada 100% con Python puro (cero HTML, cero CSS)")

# 2. st.write() es la 'navaja suiza': entiende texto, Markdown, diccionarios y DataFrames
st.write(
    "Con **Streamlit** podemos convertir cualquier análisis o modelo de Machine Learning "
    "en una aplicación interactiva en cuestión de minutos."

    "\nQUE COSAS EH."
)

# 3. Markdown enriquecido y separador visual
st.markdown("""
### ¿Qué acabas de conseguir?
- Levantar un servidor web local en `http://localhost:8501`
- Renderizar texto enriquecido con **Markdown**
- Preparar la base para añadir botones, gráficos e **Inteligencia Artificial**
""")

st.divider()

# 4. Cajas de mensajes de estado (súper útiles para dar feedback al usuario)
st.success("✅ ¡Enhorabuena! Tu entorno de Streamlit funciona a la perfección.")
st.info("ℹ️ Truco: edita este archivo, guarda (Ctrl+S) y pulsa 'Always rerun' arriba a la derecha en el navegador.")
st.warning("⚠️ Recuerda: Streamlit ejecuta este archivo entero de arriba abajo cada vez que algo cambia.")
