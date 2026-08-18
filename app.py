import re

import streamlit as st

from carnet import generar_carnet


st.set_page_config(page_title="ID-Gen Pro", page_icon="🪪", layout="wide")
st.title("🪪 ID-Gen Pro")
st.caption("Proyectos finales: Generador de identificación corporativa")

entrada, resultado = st.columns([1, 1])
with entrada:
    st.header("Configuración")
    nombre = st.text_input("Nombre completo", "Juan Pérez")
    cargo = st.text_input("Cargo", "Coordinador")
    empleado_id = st.text_input("Número de ID", "EMP-001")
    color = st.color_picker("Color de marca", "#2454B8")
    foto = st.file_uploader("Fotografía de perfil", type=["jpg", "jpeg", "png"])

with resultado:
    st.header("Vista previa")
    if foto is None:
        st.info("Sube una fotografía para generar la credencial.")
    elif not nombre.strip() or not cargo.strip() or not empleado_id.strip():
        st.warning("Completa el nombre, cargo e ID.")
    else:
        # Todo se procesa en memoria: no se crean archivos temporales en el servidor.
        png = generar_carnet(foto, nombre.strip(), cargo.strip(), empleado_id.strip(), color)
        contenido = png.getvalue()
        st.image(contenido, width=320)
        nombre_seguro = re.sub(r"[^a-zA-Z0-9_-]+", "_", nombre.strip()).strip("_") or "empleado"
        st.download_button("Descargar credencial", contenido,
                           file_name=f"carnet_{nombre_seguro}.png", mime="image/png")

