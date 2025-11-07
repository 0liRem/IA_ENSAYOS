import streamlit as st
import openai
import os
import json
import random
from PyPDF2 import PdfReader
from docx import Document
from dotenv import load_dotenv
from openai import OpenAI
from io import BytesIO
# --- CONFIGURACIÓN INICIAL ---
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai.api_key)

st.set_page_config(page_title="Asistente de Ensayos Académicos", layout="wide")
st.title("Asistente de Redacción Académica")

# --- FUNCIÓN: LEER PDF ---
def leer_pdf(archivo_pdf):
    texto = ""
    try:
        pdf = PdfReader(archivo_pdf)
        for pagina in pdf.pages:
            texto += pagina.extract_text() + "\n"
    except Exception as e:
        st.error(f"Error al leer PDF: {e}")
    return texto.strip()

# --- FUNCIÓN: LEER DOCX ---
def leer_docx(archivo_docx):
    texto = ""
    try:
        doc = Document(archivo_docx)
        for p in doc.paragraphs:
            texto += p.text + "\n"
    except Exception as e:
        st.error(f"Error al leer DOCX: {e}")
    return texto.strip()

# --- FUNCIÓN: CARGAR DATASET ---
def cargar_dataset(ruta="dataset.jsonl", k=3):
    ejemplos = []
    if os.path.exists(ruta):
        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                try:
                    data = json.loads(linea)
                    if "messages" in data:
                        ejemplos.append(data)
                except:
                    continue
    else:
        st.warning("⚠️ No se encontró el archivo dataset.jsonl")
    # Selecciona algunos ejemplos aleatorios
    return random.sample(ejemplos, k=min(k, len(ejemplos))) if ejemplos else []

# --- FUNCIÓN: MEJORAR ENSAYO ---
def mejorar_ensayo(texto, ejemplos):
    mensajes = [
        {"role": "system", "content": "Eres un experto en redacción académica. Mejora ensayos nuevos usando el mismo estilo, tono y estructura que los ejemplos siguientes."}
    ]
    
    # Añadir ejemplos de referencia
    for ej in ejemplos:
        mensajes.extend(ej["messages"])

    # Añadir el texto del usuario
    mensajes.append({"role": "user", "content": f"Mejora el siguiente ensayo:\n\n{texto}"})

    try:
        respuesta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=mensajes
        )
        return respuesta.choices[0].message.content.strip()
    except Exception as e:
        st.error(f"Error al mejorar el ensayo: {e}")
        return None

# --- INTERFAZ PRINCIPAL ---
st.markdown("Sube un archivo `.pdf` o `.docx` con tu ensayo para mejorarlo según tus ejemplos de estilo académicos.")

archivo = st.file_uploader("📎 Sube tu ensayo", type=["pdf", "docx"])

if archivo:
    # Determinar tipo de archivo
    if archivo.name.endswith(".pdf"):
        texto_original = leer_pdf(archivo)
    else:
        texto_original = leer_docx(archivo)
    
    st.subheader("📄 Texto extraído:")
    st.text_area("Contenido del ensayo:", texto_original, height=250)

    # Cargar ejemplos del dataset
    ejemplos = cargar_dataset()

    if len(texto_original) > 50:
        if st.button("✨ Mejorar redacción académica"):
            with st.spinner("Analizando y mejorando el ensayo..."):
                texto_mejorado = mejorar_ensayo(texto_original, ejemplos)
                if texto_mejorado:
                    st.success("✅ Ensayo mejorado con éxito:")
                    st.text_area("Versión mejorada:", texto_mejorado, height=400)
                    # Botones de descarga
                    col1, col2 = st.columns(2)
                    buffer = BytesIO()
                    doc = Document()
                    doc.add_heading("Ensayo Mejorado", level=1)
                    doc.add_paragraph(texto_mejorado)
                    doc.save(buffer)
                    buffer.seek(0)

                    # Botones de descarga
                    col1, col2 = st.columns(2)

                    with col1:
                        st.download_button(
                            label="💾 Descargar como .TXT",
                            data=texto_mejorado,
                            file_name="ensayo_mejorado.txt",
                            mime="text/plain"
                        )

                    with col2:
                        st.download_button(
                            label="📄 Descargar como .DOCX",
                            data=buffer,
                            file_name="ensayo_mejorado.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                        )
    else:
        st.warning("⚠️ El texto del ensayo es demasiado corto o no se pudo leer correctamente.")
